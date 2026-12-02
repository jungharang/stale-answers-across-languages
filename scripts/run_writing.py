"""Analysis I (writing): does a Mem0-style memory manager notice an update when it arrives in another language?

Setup (one prompt per item and condition):
  current memory = [old evidence turn (id "0"), 2 distractor user turns from the shared pool (ids "1", "2")]
  new retrieved facts = [new evidence turn]
  prompt = Mem0 1.0.11 update-memory prompt, verbatim (scripts/mem0_update_prompt.py), sent as one user message.
Conditions (old memory language - new fact language): EN-EN, KO-KO, EN-KO, KO-EN, and EN-RT if data/backtrans_en.json
exists (new fact translated EN->KO->EN). Distractors are fixed per item (seed 0): one English, one Korean pool turn.

Two measurements:
  gen   : greedy generation (max 1024 new tokens), parsed and applied exactly as mem0 1.0.11 add() does.
          The old memory ends as kept (NONE, or not mentioned), updated, or deleted.
  probe : force the start of the answer up to the old memory's "event" field and read the next-token
          probabilities of ADD / UPDATE / DELETE / NONE (planned fallback if >= 20% of outputs are invalid).

HW3 additions (review W1):
  --memory-format repr : as in mem0 1.0.11, the memory list and the new facts are inserted with Python str(),
                         i.e. single-quoted (HW2 setting; caused most invalid outputs).
  --memory-format json : the same lists inserted as JSON (json.dumps, ensure_ascii=False). Prompt text otherwise verbatim.
  --probe text-first   : HW2 probe; the forced prefix copies the old memory text before "event" (can bias toward NONE).
  --probe event-first  : forced prefix is {"memory" : [{"id" : "0", "event" : "  -- the old text is NOT copied first.
  --probe both         : run both probes.
  Every record stores "fmt" and "probe" so runs with different settings can share one file.

usage: python scripts/run_writing.py --model Qwen/Qwen2.5-1.5B-Instruct --out results/writing.jsonl [--load-4bit] [--mock]
       python scripts/run_writing.py --model ... --out results/writing_v2.jsonl --memory-format json --probe both
"""
import argparse, json, os, random, sys, time

sys.path.insert(0, os.path.dirname(__file__))
from mem0_update_prompt import get_update_memory_messages, remove_code_blocks, extract_json

SEED = 0
EVENTS = ["ADD", "UPDATE", "DELETE", "NONE"]
CONDS = [("EN", "EN"), ("KO", "KO"), ("EN", "KO"), ("KO", "EN")]


def load(a):
    rows = {json.loads(l)["question_id"]: json.loads(l) for l in open(a.items)}
    ko = json.load(open(a.korean))["translations"]
    from openpyxl import load_workbook
    ws = load_workbook(a.annotation, data_only=True)["Items"]
    hdr = [c.value for c in ws[1]]
    qi, ui = hdr.index("question_id"), hdr.index("Use in study? (Y/N)")
    use = [r[qi] for r in ws.iter_rows(min_row=2, values_only=True) if (r[ui] or "").strip().upper() == "Y"]
    kinds = json.load(open(a.options))
    rt = json.load(open(a.backtrans))["translations"] if os.path.exists(a.backtrans) else {}
    pool = json.load(open(a.pool))
    cand = {"EN": [], "KO": []}
    for s in pool["sessions"]:
        for i, t in enumerate(s["turns"]):
            if t["role"] != "user":
                continue
            text = ko[f"{s['session_id']}|turn{i}|user"] if s["translate"] else t["content"]
            if 30 <= len(text) <= 300:
                cand["KO" if s["translate"] else "EN"].append(text)
    items = []
    for q in use:
        r = rows[q]
        rng = random.Random(f"{SEED}-{q}")
        it = {"qid": q, "kind": kinds[q]["kind"],
              "old": {"EN": r["old_evidence"]["content"], "KO": ko[f"{q}|old"]},
              "new": {"EN": r["new_evidence"]["content"], "KO": ko[f"{q}|new"]},
              "distractors": [rng.choice(cand["EN"]), rng.choice(cand["KO"])]}
        if f"{q}|new" in rt:
            it["new"]["RT"] = rt[f"{q}|new"]
        items.append(it)
    return items, bool(rt)


def build(it, ol, nl, fmt="repr", probe="text-first"):
    memory = [{"id": "0", "text": it["old"][ol]}] + [{"id": str(i + 1), "text": d} for i, d in enumerate(it["distractors"])]
    facts = [it["new"][nl]]
    if fmt == "json":
        prompt = get_update_memory_messages(json.dumps(memory, ensure_ascii=False), json.dumps(facts, ensure_ascii=False))
    else:
        prompt = get_update_memory_messages(memory, facts)
    head = '{\n    "memory" : [\n        {\n            "id" : "0",\n'
    if probe == "event-first":
        probe_prefix = head + '            "event" : "'
    else:
        probe_prefix = head + '            "text" : ' + json.dumps(it["old"][ol], ensure_ascii=False) + ',\n            "event" : "'
    return prompt, probe_prefix


def apply_like_mem0(response):
    """Parse and apply the response the way mem0 1.0.11 Memory._add_to_vector_store does."""
    try:
        if not response or not response.strip():
            return {"valid": False}
        try:
            parsed = json.loads(remove_code_blocks(response), strict=False)
        except json.JSONDecodeError:
            parsed = json.loads(extract_json(response), strict=False)
        mems = parsed.get("memory", None)
        if not isinstance(mems, list):
            return {"valid": False}
    except Exception:
        return {"valid": False}
    old_state, new_stored, events = "kept", False, []
    for m in mems:
        if not isinstance(m, dict) or not m.get("text"):
            continue
        ev, mid = m.get("event"), m.get("id")
        events.append(f"{mid}:{ev}")
        if ev == "ADD":
            new_stored = True
        elif ev in ("UPDATE", "DELETE") and mid in ("0", "1", "2"):   # mem0 looks the id up; unknown ids fail
            if ev == "UPDATE":
                new_stored = True
            if mid == "0":
                old_state = "updated" if ev == "UPDATE" else "deleted"
    return {"valid": True, "old_state": old_state, "new_stored": new_stored, "events": events}


class Mock:
    def __init__(self):
        self.rng = random.Random(SEED)

    def generate(self, prompts):
        out = []
        for _ in prompts:
            ev = self.rng.choice(EVENTS + ["BAD"])
            out.append("not json" if ev == "BAD" else json.dumps({"memory": [{"id": "0", "text": "x", "event": ev},
                                                                           {"id": "3", "text": "y", "event": "ADD"}]}))
        return out

    def probe(self, prompts, prefixes):
        res = []
        for _ in prompts:
            w = [self.rng.random() for _ in EVENTS]; s = sum(w); res.append([x / s for x in w] + [1.0])
        return res


class HF:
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
        self.ev_ids = [self.tok.encode(e, add_special_tokens=False)[0] for e in EVENTS]
        assert len(set(self.ev_ids)) == 4, f"event first tokens are not distinct: {self.ev_ids}"

    def _chat(self, p):
        return self.tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False, add_generation_prompt=True)

    def generate(self, prompts):
        torch = self.torch
        enc = self.tok([self._chat(p) for p in prompts], return_tensors="pt", padding=True).to(self.model.device)
        with torch.no_grad():
            out = self.model.generate(**enc, max_new_tokens=1024, do_sample=False, temperature=None, top_p=None,
                                      top_k=None, pad_token_id=self.tok.pad_token_id)
        return self.tok.batch_decode(out[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)

    def probe(self, prompts, prefixes):
        torch = self.torch
        texts = [self._chat(p) + pre for p, pre in zip(prompts, prefixes)]
        enc = self.tok(texts, return_tensors="pt", padding=True).to(self.model.device)
        with torch.no_grad():
            logits = self.model(**enc).logits[:, -1, :].float()
        if torch.isnan(logits).any():
            raise RuntimeError("NaN in logits (fp16 overflow?). Re-run with a smaller batch.")
        full = torch.softmax(logits, dim=-1)
        sub = full[:, self.ev_ids]
        return [[round(float(x), 5) for x in (row / row.sum())] + [round(float(row.sum()), 5)] for row in sub]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode", choices=["both", "probe", "gen"], default="both")
    ap.add_argument("--memory-format", choices=["repr", "json"], default="repr")
    ap.add_argument("--probe", choices=["text-first", "event-first", "both"], default="text-first")
    ap.add_argument("--items", default="data/ku68.jsonl")
    ap.add_argument("--korean", default="data/ko_final.json")
    ap.add_argument("--options", default="data/options_en.json")
    ap.add_argument("--annotation", default="data/HW2_old_answer_annotation.xlsx")
    ap.add_argument("--pool", default="data/distractor_pool.json")
    ap.add_argument("--backtrans", default="data/backtrans_en.json")
    ap.add_argument("--batch-size", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--load-4bit", action="store_true")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--show-prompt", action="store_true")
    a = ap.parse_args()

    items, has_rt = load(a)
    if a.limit:
        items = items[:a.limit]
    conds = CONDS + ([("EN", "RT")] if has_rt else [])
    todo = [(it, ol, nl) for it in items for ol, nl in conds if nl in it["new"]]
    probes = ["text-first", "event-first"] if a.probe == "both" else [a.probe]
    if a.show_prompt:
        for pk in probes:
            p, pre = build(todo[2][0], todo[2][1], todo[2][2], a.memory_format, pk)
            print(p, f"\n===== probe prefix ({pk}) =====\n", pre)
        return
    done = set()
    if os.path.exists(a.out):   # HW2 records have no fmt/probe fields: they are repr / text-first
        done = {(r["model"], r["qid"], r["langs"], r["mode"], r.get("fmt", "repr"),
                 r.get("probe", "text-first") if r["mode"] == "probe" else "-") for r in map(json.loads, open(a.out))}
    modes = (["probe:" + pk for pk in probes] + ["gen"]) if a.mode == "both" else (
        ["probe:" + pk for pk in probes] if a.mode == "probe" else ["gen"])
    print(f"items: {len(items)} | conditions: {len(conds)} | prompts per mode: {len(todo)} | "
          f"memory format: {a.memory_format} | modes: {modes}")
    runner = Mock() if a.mock else HF(a.model, a.load_4bit)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    for mode_full in modes:
        mode, pk = (mode_full.split(":") + ["-"])[:2]
        work = [x for x in todo if (a.model, x[0]["qid"], f"{x[1]}-{x[2]}", mode, a.memory_format, pk) not in done]
        print(f"[{mode_full}] to run: {len(work)}", flush=True)
        t0 = time.time()
        bs = a.batch_size * (2 if mode == "probe" else 1)
        with open(a.out, "a") as f:
            for b in range(0, len(work), bs):
                batch = work[b:b + bs]
                built = [build(it, ol, nl, a.memory_format, pk if pk != "-" else "text-first") for it, ol, nl in batch]
                if mode == "probe":
                    res = runner.probe([p for p, _ in built], [pre for _, pre in built])
                else:
                    res = runner.generate([p for p, _ in built])
                for (it, ol, nl), r in zip(batch, res):
                    rec = {"model": a.model, "qid": it["qid"], "kind": it["kind"], "langs": f"{ol}-{nl}", "mode": mode,
                           "fmt": a.memory_format}
                    if mode == "probe":
                        rec["probe"] = pk
                    if mode == "probe":
                        rec.update(dict(zip(["p_add", "p_update", "p_delete", "p_none", "mass"], r)))
                    else:
                        rec.update(apply_like_mem0(r)); rec["raw"] = r
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
                n = b + len(batch)
                if n % (bs * 10) == 0 or n == len(work):
                    el = time.time() - t0
                    print(f"  [{mode_full}] {n}/{len(work)} | {el/60:.1f} min | ~{el/n*(len(work)-n)/60:.1f} min left", flush=True)
    print("saved", a.out)


if __name__ == "__main__":
    main()
