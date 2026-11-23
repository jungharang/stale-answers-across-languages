"""Fact-order table for Analysis III: stale rate (picked the OLD answer) by model, dates, and which fact came first.
All 49 items, all language conditions and option orders (no comprehension filter).
usage: python fact_order.py results/reading.jsonl results/reading_fact_order.md
"""
import json, sys, collections
src, out = sys.argv[1:3]
c = collections.defaultdict(list)
for l in open(src):
    r = json.loads(l)
    if r["setting"] == "main":
        c[(r["model"], r["dates"], r["order"])].append(r["chosen"] == "old")
L = ["# Analysis III: stale rate by fact order", "", "All 49 items, all language conditions and option orders (no filter).", "",
     "| model | dates | old fact first | new fact first | difference (pp) |", "|---|---|---|---|---|"]
for m in sorted({k[0] for k in c}, key=lambda m: ("1.5B" not in m, "3B" not in m)):
    for d in (False, True):
        o, n = c[(m, d, "old_first")], c[(m, d, "new_first")]
        po, pn = 100 * sum(o) / len(o), 100 * sum(n) / len(n)
        L.append(f"| {m.split('/')[-1]} | {'shown' if d else 'none'} | {po:.1f}% | {pn:.1f}% | {pn-po:+.1f} |")
open(out, "w").write("\n".join(L) + "\n"); print("\n".join(L))
