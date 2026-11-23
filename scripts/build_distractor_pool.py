"""Build the fixed distractor pool shared by all items (Analysis II).

Draws POOL_SIZE sessions from LongMemEval_S that are not evidence sessions of
any question, then marks half of them for translation into Korean.

usage: python build_distractor_pool.py LONGMEMEVAL_S data/ku68.jsonl data/distractor_pool.json
"""
import json, random, sys

POOL_SIZE = 40
SEED = 13

s_path, items_path, out_path = sys.argv[1:4]
data = json.load(open(s_path))
item_ids = {json.loads(l)["question_id"] for l in open(items_path)}

# every session that holds evidence for ANY question is excluded
evidence_ids = set()
for x in data:
    evidence_ids.update(x.get("answer_session_ids", []))
    for sid, sess in zip(x["haystack_session_ids"], x["haystack_sessions"]):
        if any(t.get("has_answer") for t in sess):
            evidence_ids.add(sid)

candidates = {}
for x in data:
    for sid, sess in zip(x["haystack_session_ids"], x["haystack_sessions"]):
        if sid in evidence_ids or sid in candidates:
            continue
        if not any(t["role"] == "user" for t in sess):
            continue
        candidates[sid] = [{"role": t["role"], "content": t["content"]} for t in sess]

ids = sorted(candidates)
rng = random.Random(SEED)
pool_ids = rng.sample(ids, POOL_SIZE)
translate_ids = set(rng.sample(pool_ids, POOL_SIZE // 2))

pool = [{"session_id": sid, "translate": sid in translate_ids, "turns": candidates[sid]} for sid in pool_ids]
json.dump({"seed": SEED, "pool_size": POOL_SIZE, "n_candidates": len(ids), "sessions": pool},
          open(out_path, "w"), ensure_ascii=False, indent=1)

n_turns = sum(len(s["turns"]) for s in pool)
chars_tr = sum(len(t["content"]) for s in pool if s["translate"] for t in s["turns"])
print(f"questions in file: {len(data)} | our items found: {len(item_ids & {x['question_id'] for x in data})}")
print(f"candidate distractor sessions: {len(ids)} | pool: {len(pool)} sessions, {n_turns} turns")
print(f"characters to translate in the pool: {chars_tr:,}")
