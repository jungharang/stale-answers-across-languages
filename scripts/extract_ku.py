"""Extract LongMemEval knowledge-update items with exactly two evidence user turns."""
import json, sys, collections
src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))
ku = [x for x in d if x["question_type"] == "knowledge-update"]
stats = collections.Counter()
rows = []
for x in ku:
    ev = []
    for si, (sid, date, sess) in enumerate(zip(x["haystack_session_ids"], x["haystack_dates"], x["haystack_sessions"])):
        for ti, t in enumerate(sess):
            if t.get("has_answer"):
                ev.append(dict(session_id=sid, session_date=date, session_idx=si, turn_idx=ti, role=t["role"], content=t["content"]))
    roles = collections.Counter(e["role"] for e in ev)
    stats[(len(ev), roles.get("user", 0))] += 1
    if len(ev) == 2 and all(e["role"] == "user" for e in ev):
        ev.sort(key=lambda e: (e["session_date"], e["session_idx"], e["turn_idx"]))
        rows.append(dict(question_id=x["question_id"], question=x["question"], new_answer=x["answer"],
                         question_date=x["question_date"], old_evidence=ev[0], new_evidence=ev[1],
                         same_session=ev[0]["session_id"] == ev[1]["session_id"],
                         same_date=ev[0]["session_date"] == ev[1]["session_date"]))
print("knowledge-update items:", len(ku))
print("(n_evidence_turns, n_user) -> count:", dict(stats))
print("kept:", len(rows), "| same session:", sum(r["same_session"] for r in rows), "| same date:", sum(r["same_date"] for r in rows))
with open(out, "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
