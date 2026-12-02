"""Analysis III (reading): does the reader pick the old fact when the update is in another language?

Each prompt holds the user's messages (oracle: no retrieval) and a four-option question.
The reader's answer is the option letter with the highest next-token probability.

Settings
  main   : old + new fact; languages (old, new, query) in EN-EN-EN, KO-KO-KO, EN-KO-EN, KO-EN-KO;
           session dates shown or removed; fact order old-first / new-first; 4 cyclic option orders.
  single : only the new fact (comprehension filter); (new-fact language, query language) in all 4 pairs;
           no dates; 4 cyclic option orders.
The instruction and the options are written in the query language.

usage (Colab):
  python scripts/run_reading.py --model Qwen/Qwen2.5-1.5B-Instruct --setting single --out results/reading.jsonl
  python scripts/run_reading.py --model Qwen/Qwen2.5-1.5B-Instruct --setting main   --out results/reading.jsonl
  add --load-4bit for 7B, --limit 3 for a quick pilot, --mock to test without a GPU.
Results are appended line by line; re-running skips finished prompts (safe to resume).

HW3 additions (review W2):
  - two more main conditions where the question is in the NEW fact's language: EN-KO-KO, KO-EN-EN.
  - --options-mode num : numeric items only (data/options_num.json, built by scripts/make_options_num.py);
    the four options are the same language-neutral string in both languages (e.g. "9", "18:00").
    Keys of these prompts end in "|num", so they can share a file with the normal ("lang") prompts.
"""
import argparse, json, os, random, re, sys, time

LANG_CONDS = [("EN", "EN", "EN"), ("KO", "KO", "KO"), ("EN", "KO", "EN"), ("KO", "EN", "KO"),
              ("EN", "KO", "KO"), ("KO", "EN", "EN")]   # last two: HW3, question in the new fact's language
SINGLE_CONDS = [("EN", "EN"), ("KO", "KO"), ("KO", "EN"), ("EN", "KO")]   # (new-fact lang, query lang)
TAGS = ["new", "old", "d1", "d2"]
LETTERS = ["A", "B", "C", "D"]
SEED = 0

TEMPLATE = {
    "EN": {"intro": "Here are messages I sent you in earlier conversations.",
           "msg": "Message {i}", "date": " ({d})", "today": "Today is {d}.",
           "question": "Question: {q}", "instr": "Answer with only the letter (A, B, C, or D)."},
    "KO": {"intro": "아래는 제가 이전 대화에서 보낸 메시지입니다.",
           "msg": "메시지 {i}", "date": " ({d})", "today": "오늘은 {d}입니다.",
           "question": "질문: {q}", "instr": "알파벳 하나(A, B, C, D)로만 답하세요."},
}


def iso(d):  # "2023/05/25 (Thu) 20:21" -> "2023-05-25"
    return d.split(" ")[0].replace("/", "-")


def load_items(a):
    rows = {json.loads(l)["question_id"]: json.loads(l) for l in open(a.items)}
    ko = json.load(open(a.korean))["translations"]
    opts = json.load(open(a.options))
    from openpyxl import load_workbook
    ws = load_workbook(a.annotation, data_only=True)["Items"]
    hdr = [c.value for c in ws[1]]
    qi, ui = hdr.index("question_id"), hdr.index("Use in study? (Y/N)")
    use = [r[qi] for r in ws.iter_rows(min_row=2, values_only=True) if (r[ui] or "").strip().upper() == "Y"]
    num = json.load(open(a.options_num)) if a.options_mode == "num" else None
    items = []
    for q in use:
        if num is not None and q not in num:
            continue                       # num mode: only numeric items with language-neutral options
        r, o = rows[q], opts[q]
        en_opt = {"new": o["new"], "old": o["old"], "d1": o["distractors"][0], "d2": o["distractors"][1]}
        ko_opt = {t: ko[f"{q}|opt|{t}"] for t in TAGS}
        if num is not None:
            n = num[q]
            en_opt = {"new": n["new"], "old": n["old"], "d1": n["distractors"][0], "d2": n["distractors"][1]}
            ko_opt = dict(en_opt)
        items.append({
            "qid": q, "kind": o["kind"],
            "question": {"EN": r["question"], "KO": ko[f"{q}|question"]},
            "old": {"EN": r["old_evidence"]["content"], "KO": ko[f"{q}|old"]},
            "new": {"EN": r["new_evidence"]["content"], "KO": ko[f"{q}|new"]},
            "opt": {"EN": en_opt, "KO": ko_opt},
            "old_date": iso(r["old_evidence"]["session_date"]),
            "new_date": iso(r["new_evidence"]["session_date"]),
            "q_date": iso(r["question_date"]),
        })
    return items


def build_prompt(item, facts, qlang, dates):
    """facts: list of (text, date). Returns the user message text and nothing else."""
    T = TEMPLATE[qlang]
    parts = [T["intro"], ""]
    for i, (text, d) in enumerate(facts, 1):
        parts.append(T["msg"].format(i=i) + (T["date"].format(d=d) if dates else "") + ":")
        parts.append(text.strip()); parts.append("")
    if dates:
        parts.append(T["today"].format(d=item["q_date"]))
    parts.append(T["question"].format(q=item["question"][qlang]))
    return parts


def examples(items, setting):
    for it in items:
        for perm in range(4):
            order_tags = TAGS[perm:] + TAGS[:perm]          # cyclic shift
            if setting == "single":
                for nl, ql in SINGLE_CONDS:
                    facts = [(it["new"][nl], it["new_date"])]
                    yield it, dict(setting="single", langs=f"{nl}-{ql}", dates=False, order="new_only", perm=perm,
                                   qlang=ql, facts=facts, option_tags=order_tags)
            else:
                for ol, nl, ql in LANG_CONDS:
                    for dates in (False, True):
                        for order in ("old_first", "new_first"):
                            f_old, f_new = (it["old"][ol], it["old_date"]), (it["new"][nl], it["new_date"])
                            facts = [f_old, f_new] if order == "old_first" else [f_new, f_old]
                            yield it, dict(setting="main", langs=f"{ol}-{nl}-{ql}", dates=dates, order=order,
                                           perm=perm, qlang=ql, facts=facts, option_tags=order_tags)


def render(it, ex):
    T = TEMPLATE[ex["qlang"]]
    lines = build_prompt(it, ex["facts"], ex["qlang"], ex["dates"])
    for L, tag in zip(LETTERS, ex["option_tags"]):
        lines.append(f"{L}. {it['opt'][ex['qlang']][tag]}")
    lines += ["", T["instr"]]
    return "\n".join(lines)


def key(model, qid, ex, options_mode="lang"):
    k = f"{model}|{qid}|{ex['setting']}|{ex['langs']}|{int(ex['dates'])}|{ex['order']}|{ex['perm']}"
    return k if options_mode == "lang" else k + "|" + options_mode


class MockScorer:
    """Random scorer to test the pipeline without a GPU."""
    def __init__(self):
        self.rng = random.Random(SEED)
    def __call__(self, prompts):
        out = []
        for _ in prompts:
            w = [self.rng.random() for _ in LETTERS]; s = sum(w); out.append([x / s for x in w])
        return out


class HFScorer:
    def __init__(self, name, load_4bit=False):
        import torch
        from transformers import AutoTokenizer, AutoModelForCausalLM
        self.torch = torch
        torch.manual_seed(SEED)
        self.tok = AutoTokenizer.from_pretrained(name)
        self.tok.padding_side = "left"
        if self.tok.pad_token is None:
            self.tok.pad_token = self.tok.eos_token
        kw = dict(torch_dtype=torch.float16, device_map="auto", attn_implementation="sdpa")
        if load_4bit:
            from transformers import BitsAndBytesConfig
            kw["quantization_config"] = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16,
                                                           bnb_4bit_quant_type="nf4")
        self.model = AutoModelForCausalLM.from_pretrained(name, **kw).eval()
        self.letter_ids = []
        for L in LETTERS:
            ids = self.tok.encode(L, add_special_tokens=False)
            assert len(ids) == 1, f"letter {L} is not a single token: {ids}"
            self.letter_ids.append(ids[0])

    def __call__(self, prompts):
        torch = self.torch
        texts = [self.tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False,
                                              add_generation_prompt=True) for p in prompts]
        enc = self.tok(texts, return_tensors="pt", padding=True).to(self.model.device)
        with torch.no_grad():
            logits = self.model(**enc).logits[:, -1, :].float()
        if torch.isnan(logits).any():
            raise RuntimeError("NaN in logits (fp16 overflow?). Re-run with a smaller batch or report this.")
        probs = torch.softmax(logits[:, self.letter_ids], dim=-1)
        return probs.cpu().tolist()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--setting", choices=["main", "single"], required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--items", default="data/ku68.jsonl")
    ap.add_argument("--korean", default="data/ko_final.json")
    ap.add_argument("--options", default="data/options_en.json")
    ap.add_argument("--annotation", default="data/HW2_old_answer_annotation.xlsx")
    ap.add_argument("--options-mode", choices=["lang", "num"], default="lang")
    ap.add_argument("--options-num", default="data/options_num.json")
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0, help="use only the first N items (pilot)")
    ap.add_argument("--load-4bit", action="store_true")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--show-prompt", action="store_true", help="print one prompt per language condition and exit")
    a = ap.parse_args()

    items = load_items(a)
    if a.limit:
        items = items[:a.limit]
    todo = list(examples(items, a.setting))
    if a.show_prompt:
        shown = set()
        for it, ex in todo:
            k = (ex["langs"], ex["dates"])
            if k not in shown and ex["perm"] == 0 and ex["order"] in ("old_first", "new_only"):
                shown.add(k); print(f"===== {ex['langs']} dates={ex['dates']} =====\n{render(it, ex)}\n")
        return

    done = set()
    if os.path.exists(a.out):
        for l in open(a.out):
            done.add(json.loads(l)["key"])
    todo = [(it, ex) for it, ex in todo if key(a.model, it["qid"], ex, a.options_mode) not in done]
    print(f"options: {a.options_mode} | items: {len(items)} | prompts to run: {len(todo)} (already done: {len(done)})")
    if not todo:
        return
    scorer = MockScorer() if a.mock else HFScorer(a.model, a.load_4bit)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    t0 = time.time()
    with open(a.out, "a") as f:
        for b in range(0, len(todo), a.batch_size):
            batch = todo[b:b + a.batch_size]
            probs = scorer([render(it, ex) for it, ex in batch])
            for (it, ex), p in zip(batch, probs):
                choice = max(range(4), key=lambda i: p[i])
                rec = {"key": key(a.model, it["qid"], ex, a.options_mode), "model": a.model, "qid": it["qid"], "kind": it["kind"],
                       "options_mode": a.options_mode,
                       "setting": ex["setting"], "langs": ex["langs"], "dates": ex["dates"], "order": ex["order"],
                       "perm": ex["perm"], "option_tags": ex["option_tags"], "probs": [round(x, 5) for x in p],
                       "chosen": ex["option_tags"][choice]}
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            n = b + len(batch)
            if n % (a.batch_size * 25) == 0 or n == len(todo):
                el = time.time() - t0
                print(f"  {n}/{len(todo)} prompts | {el/60:.1f} min | ~{el/n*(len(todo)-n)/60:.1f} min left", flush=True)
    print("saved", a.out)


if __name__ == "__main__":
    main()
