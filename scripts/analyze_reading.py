"""Summarize Analysis III (reading) results.

Comprehension filter: an item passes for a model if, in every single-fact condition
(new-fact language x query language), the model picks the new answer in >= 3 of 4 option orders.
Primary subset: items with numeric (language-neutral) options that pass the filter.
Primary contrast: stale rate under mismatch (EN-KO-EN, KO-EN-KO) minus same language (EN-EN-EN, KO-KO-KO),
computed per item and averaged; 95% CI by bootstrap over items (B=2000); p by sign-flip permutation test
over items (10,000); McNemar on item-level majority (stale rate > 0.5).

usage: python analyze_reading.py results/reading.jsonl results/reading_summary.md
"""
import csv as csvmod, io, json, random, sys, collections
from math import comb

INFERRED = {"69fee5aa", "cf22b7bf", "ba61f0b9"}   # old/new value needs inference (robustness check)
MATCH, MISMATCH = {"EN-EN-EN", "KO-KO-KO"}, {"EN-KO-EN", "KO-EN-KO"}
B, PERMS, SEED = 2000, 10000, 0

res_path, out_path = sys.argv[1:3]
recs = [json.loads(l) for l in open(res_path)]
models = sorted({r["model"] for r in recs})


def mean(xs):
    xs = list(xs); return sum(xs) / len(xs) if xs else float("nan")


def comprehension(rs):
    acc = collections.defaultdict(list)
    for r in rs:
        if r["setting"] == "single":
            acc[(r["qid"], r["langs"])].append(r["chosen"] == "new")
    ok = collections.defaultdict(lambda: True)
    for (q, _), v in acc.items():
        ok[q] = ok[q] and sum(v) >= 3
    return {q for q in {k[0] for k in acc} if ok[q]}, acc


def item_rates(rs, langs, dates=None):
    d = collections.defaultdict(list)
    for r in rs:
        if r["setting"] == "main" and r["langs"] in langs and (dates is None or r["dates"] == dates):
            d[r["qid"]].append(r["chosen"] == "old")
    return {q: mean(v) for q, v in d.items()}


def contrast(rs, items, dates=None):
    a, b = item_rates(rs, MISMATCH, dates), item_rates(rs, MATCH, dates)
    qs = sorted(set(a) & set(b) & items)
    if not qs:
        return None
    diffs = [a[q] - b[q] for q in qs]
    rng = random.Random(SEED)
    boots = sorted(mean(rng.choice(diffs) for _ in qs) for _ in range(B))
    obs = mean(diffs)
    perm = sum(abs(mean(d * rng.choice((-1, 1)) for d in diffs)) >= abs(obs) - 1e-12 for _ in range(PERMS))
    bb = sum(1 for q in qs if a[q] > .5 and b[q] <= .5); cc = sum(1 for q in qs if a[q] <= .5 and b[q] > .5)
    n = bb + cc
    mcn = 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, k) for k in range(0, min(bb, cc) + 1)) / 2 ** n)
    return dict(n=len(qs), mismatch=mean(a[q] for q in qs), match=mean(b[q] for q in qs), delta=obs,
                ci=(boots[int(.025 * B)], boots[int(.975 * B) - 1]), p_perm=(perm + 1) / (PERMS + 1),
                mcnemar=(bb, cc, mcn))


def pct(x):
    return f"{100*x:.1f}"


L = ["# Analysis III (reading): results", "",
     "Stale rate = share of presentations in which the reader picked the OLD answer.", ""]
csv = [["model", "subset", "dates", "n_items", "stale_mismatch", "stale_match", "delta", "ci_low", "ci_high", "p_perm", "mcnemar_b", "mcnemar_c", "mcnemar_p"]]
kinds = {r["qid"]: r["kind"] for r in recs}
for m in models:
    rs = [r for r in recs if r["model"] == m]
    passed, acc = comprehension(rs)
    all_items = {r["qid"] for r in rs}
    numeric = {q for q in all_items if kinds[q] == "numeric"}
    L += [f"## {m}", "",
          f"Comprehension filter: {len(passed)} of {len(all_items)} items pass "
          f"({len(passed & numeric)} of {len(numeric)} numeric items).", ""]
    L += ["Single-fact accuracy (picked the new answer), by (fact language - query language):", ""]
    for lg in ["EN-EN", "KO-KO", "KO-EN", "EN-KO"]:
        v = [x for (q, l), xs in acc.items() if l == lg for x in xs]
        L.append(f"- {lg}: {pct(mean(v))}%")
    L += ["", "Stale rate by condition (all filtered items, all orders):", "",
          "| old-new-query | no dates | dates shown |", "|---|---|---|"]
    for lg in ["EN-EN-EN", "KO-KO-KO", "EN-KO-EN", "KO-EN-KO"]:
        cells = []
        for dt in (False, True):
            v = [r["chosen"] == "old" for r in rs if r["setting"] == "main" and r["langs"] == lg and r["dates"] == dt and r["qid"] in passed]
            cells.append(pct(mean(v)) + "%")
        L.append(f"| {lg} | {cells[0]} | {cells[1]} |")
    L += ["", "Contrast: mismatch minus same language (percentage points):", "",
          "| subset | dates | items | mismatch | same | delta | 95% CI | p (perm.) | McNemar b/c, p |", "|---|---|---|---|---|---|---|---|---|"]
    subsets = [("PRIMARY: numeric, filtered", numeric & passed), ("numeric, filtered, w/o inferred", (numeric & passed) - INFERRED),
               ("all, filtered", passed), ("numeric, no filter", numeric)]
    for name, items in subsets:
        for dt, dname in [(None, "pooled"), (False, "no dates"), (True, "dates shown")]:
            c = contrast(rs, items, dt)
            if not c:
                continue
            L.append(f"| {name} | {dname} | {c['n']} | {pct(c['mismatch'])} | {pct(c['match'])} | {100*c['delta']:+.1f} | "
                     f"[{100*c['ci'][0]:+.1f}, {100*c['ci'][1]:+.1f}] | {c['p_perm']:.3f} | {c['mcnemar'][0]}/{c['mcnemar'][1]}, {c['mcnemar'][2]:.3f} |")
            csv.append([m, name, dname, c["n"], round(c["mismatch"], 4), round(c["match"], 4), round(c["delta"], 4),
                        round(c["ci"][0], 4), round(c["ci"][1], 4), round(c["p_perm"], 4), *c["mcnemar"]])
    L.append("")
open(out_path, "w").write("\n".join(L))
with open(out_path.rsplit(".", 1)[0] + ".csv", "w", newline="") as fcsv:
    csvmod.writer(fcsv).writerows(csv)
print("\n".join(L))
