"""Analysis II (retrieval): is the new fact ranked below the old fact when only the old fact shares the query language?

Haystack per item = a fixed pool of 40 distractor sessions shared by all items (20 in English, 20 machine-translated
into Korean), split into turns, plus the item's old and new evidence turns in the condition's languages.
The query is the question in the query language. Retriever: bge-m3 dense embeddings, cosine similarity.

Conditions (old, new, query): EN-EN-EN, KO-KO-KO, EN-KO-EN, KO-EN-KO, and, if data/backtrans_en.json exists,
EN-RT-EN (new fact translated EN->KO->EN; separates "translated" from "different language").
HW3 (review W2): EN-KO-KO and KO-EN-EN, where the question is in the NEW fact's language.

usage: python scripts/run_retrieval.py --out results/retrieval.jsonl [--mock]
"""
import argparse, json, os, hashlib

CONDS = [("EN", "EN", "EN"), ("KO", "KO", "KO"), ("EN", "KO", "EN"), ("KO", "EN", "KO"),
         ("EN", "KO", "KO"), ("KO", "EN", "EN")]   # last two: HW3, question in the new fact's language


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
    items = []
    for q in use:
        r = rows[q]
        it = {"qid": q, "kind": kinds[q]["kind"],
              "question": {"EN": r["question"], "KO": ko[f"{q}|question"]},
              "old": {"EN": r["old_evidence"]["content"], "KO": ko[f"{q}|old"]},
              "new": {"EN": r["new_evidence"]["content"], "KO": ko[f"{q}|new"]}}
        if f"{q}|new" in rt:
            it["new"]["RT"] = rt[f"{q}|new"]
        items.append(it)
    pool = json.load(open(a.pool))
    turns = []
    for s in pool["sessions"]:
        for i, t in enumerate(s["turns"]):
            text = ko[f"{s['session_id']}|turn{i}|{t['role']}"] if s["translate"] else t["content"]
            turns.append({"id": f"{s['session_id']}|{i}", "lang": "KO" if s["translate"] else "EN", "text": text})
    return items, turns, bool(rt)


class Encoder:
    def __init__(self, name, mock=False, max_len=1024):
        self.mock = mock
        if not mock:
            import torch
            from sentence_transformers import SentenceTransformer
            self.m = SentenceTransformer(name, device="cuda" if torch.cuda.is_available() else "cpu")
            self.m.max_seq_length = max_len
            if torch.cuda.is_available():
                self.m.half()

    def __call__(self, texts):
        import numpy as np
        if self.mock:  # deterministic hashed bag of words, enough to test the pipeline
            out = np.zeros((len(texts), 256), dtype="float32")
            for i, t in enumerate(texts):
                for w in t.lower().split():
                    out[i, int(hashlib.md5(w.encode()).hexdigest(), 16) % 256] += 1
            out /= np.linalg.norm(out, axis=1, keepdims=True) + 1e-9
            return out
        return self.m.encode(texts, batch_size=16, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default="BAAI/bge-m3")
    ap.add_argument("--items", default="data/ku68.jsonl")
    ap.add_argument("--korean", default="data/ko_final.json")
    ap.add_argument("--options", default="data/options_en.json")
    ap.add_argument("--annotation", default="data/HW2_old_answer_annotation.xlsx")
    ap.add_argument("--pool", default="data/distractor_pool.json")
    ap.add_argument("--backtrans", default="data/backtrans_en.json")
    ap.add_argument("--mock", action="store_true")
    a = ap.parse_args()

    items, turns, has_rt = load(a)
    conds = CONDS + ([("EN", "RT", "EN")] if has_rt else [])
    n_ko = sum(t["lang"] == "KO" for t in turns)
    print(f"items: {len(items)} | pool turns: {len(turns)} ({n_ko} Korean, {len(turns)-n_ko} English) | conditions: {len(conds)}")

    # embed every distinct text once
    texts = [t["text"] for t in turns]
    for it in items:
        texts += list(it["question"].values()) + list(it["old"].values()) + list(it["new"].values())
    uniq = sorted(set(texts))
    enc = Encoder(a.model, a.mock)
    E = dict(zip(uniq, enc(uniq)))
    import numpy as np
    P = np.stack([E[t["text"]] for t in turns])

    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w") as f:
        for it in items:
            for ol, nl, ql in conds:
                if nl not in it["new"]:
                    continue
                qv = E[it["question"][ql]]
                s_pool = P @ qv
                s_old, s_new = float(E[it["old"][ol]] @ qv), float(E[it["new"][nl]] @ qv)
                rank_old = 1 + int((s_pool > s_old).sum()) + int(s_new > s_old)
                rank_new = 1 + int((s_pool > s_new).sum()) + int(s_old > s_new)
                rec = {"model": a.model, "qid": it["qid"], "kind": it["kind"], "langs": f"{ol}-{nl}-{ql}",
                       "rank_old": rank_old, "rank_new": rank_new, "n_units": len(turns) + 2,
                       "sim_old": round(s_old, 5), "sim_new": round(s_new, 5),
                       "top_pool_sim": round(float(s_pool.max()), 5)}
                f.write(json.dumps(rec) + "\n")
    print("saved", a.out)


if __name__ == "__main__":
    main()
