"""Random examples and failure cases for the paper (Section 4.4). Deterministic (seed 0).

Random item: random.Random(0).choice(sorted numeric item ids).
Failure cases: random.Random(0).choice over items where the same-language condition succeeds and the mismatch fails:
  writing  (7B probe): P(old kept) < 0.5 in EN-EN and > 0.5 in EN-KO
  retrieval (bge-m3) : new above old in KO-KO-KO, new below old in KO-EN-KO
  reading  (7B, no dates): stale in <= 2 of 8 presentations in EN-EN-EN and >= 6 of 8 in EN-KO-EN
usage: python scripts/examples.py
"""
import json, random
W = [json.loads(l) for l in open("results/writing.jsonl")]
T = [json.loads(l) for l in open("results/retrieval.jsonl")]
R = [json.loads(l) for l in open("results/reading.jsonl")]
opt = json.load(open("data/options_en.json"))
num = sorted({r["qid"] for r in T if r["kind"] == "numeric"})
wp = {(r["qid"], r["langs"]): r for r in W if "7B" in r["model"] and r["mode"] == "probe"}
wg = {(r["qid"], r["langs"]): r for r in W if "7B" in r["model"] and r["mode"] == "gen"}
tr = {(r["qid"], r["langs"]): r for r in T}
keep = lambda q, l: 1 - wp[(q, l)]["p_update"] - wp[(q, l)]["p_delete"]
def stale(q, l, model="7B", dates=None):
    v = [x["chosen"] == "old" for x in R if model in x["model"] and x["qid"] == q and x["langs"] == l
         and x["setting"] == "main" and (dates is None or x["dates"] == dates)]
    return f"{sum(v)}/{len(v)}"
q = random.Random(0).choice(num)
print(f"Random item {q}: old {opt[q]['old']} -> new {opt[q]['new']}")
for wl, ql in [("EN-EN", "EN-EN-EN"), ("KO-KO", "KO-KO-KO"), ("EN-KO", "EN-KO-EN"), ("KO-EN", "KO-EN-KO")]:
    g = wg[(q, wl)]
    print(f"  {wl}: writing P(old kept) {100*keep(q, wl):.1f}% (gen: {g['old_state'] if g['valid'] else 'invalid'}) | "
          f"rank new/old {tr[(q, ql)]['rank_new']}/{tr[(q, ql)]['rank_old']} | stale 1.5B {stale(q, ql, '1.5B')} "
          f"3B {stale(q, ql, '3B')} 7B {stale(q, ql)}")
cw = [x for x in num if keep(x, "EN-KO") > 0.5 and keep(x, "EN-EN") < 0.5]
cr = [x for x in num if tr[(x, "KO-EN-KO")]["rank_new"] > tr[(x, "KO-EN-KO")]["rank_old"]
      and tr[(x, "KO-KO-KO")]["rank_new"] < tr[(x, "KO-KO-KO")]["rank_old"]]
cd = [x for x in num if int(stale(x, "EN-KO-EN", dates=False).split("/")[0]) >= 6
      and int(stale(x, "EN-EN-EN", dates=False).split("/")[0]) <= 2]
a, b, c = (random.Random(0).choice(L) for L in (cw, cr, cd))
print(f"Writing failure ({len(cw)} candidates): {a}  P(old kept) EN-EN {100*keep(a,'EN-EN'):.1f}% EN-KO {100*keep(a,'EN-KO'):.1f}%")
print(f"Retrieval failure ({len(cr)} candidates): {b}  " + "; ".join(
    f"{l} rank new/old {tr[(b,l)]['rank_new']}/{tr[(b,l)]['rank_old']} sim {tr[(b,l)]['sim_new']:.3f}/{tr[(b,l)]['sim_old']:.3f}" for l in ("KO-KO-KO", "KO-EN-KO")))
print(f"Reading failure ({len(cd)} candidates): {c}  7B stale EN-EN-EN {stale(c,'EN-EN-EN',dates=False)} (dates {stale(c,'EN-EN-EN',dates=True)}), "
      f"EN-KO-EN {stale(c,'EN-KO-EN',dates=False)} (dates {stale(c,'EN-KO-EN',dates=True)})")
