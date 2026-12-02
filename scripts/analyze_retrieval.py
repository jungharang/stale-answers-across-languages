"""Summarize Analysis II (retrieval).

Per item and condition: rank inversion = new fact ranked below the old fact; Recall@k of the new fact (k = 5, 10).
Contrast: mismatch (EN-KO-EN, KO-EN-KO) minus same language (EN-EN-EN, KO-KO-KO), per item then averaged;
95% CI by bootstrap over items (B=2000); p by sign-flip permutation test (10,000).

HW3: if EN-KO-KO / KO-EN-EN exist (question in the NEW fact's language), also
  "mismatch, query=new - same": (EN-KO-KO, KO-EN-EN) - (KO-KO-KO, EN-EN-EN), paired so the query language is equal
  "query in old - query in new": (EN-KO-EN, KO-EN-KO) - (EN-KO-KO, KO-EN-EN), same facts, only the question differs

usage: python analyze_retrieval.py results/retrieval.jsonl results/retrieval_summary.md
"""
import csv, json, random, sys, collections

MATCH, MISMATCH = {"EN-EN-EN", "KO-KO-KO"}, {"EN-KO-EN", "KO-EN-KO"}
B, PERMS, SEED = 2000, 10000, 0
res_path, out_path = sys.argv[1:3]
recs = [json.loads(l) for l in open(res_path)]


def mean(xs):
    xs = list(xs); return sum(xs) / len(xs) if xs else float("nan")


METRICS = {"rank inversion": lambda r: r["rank_new"] > r["rank_old"],
           "Recall@5 (new)": lambda r: r["rank_new"] <= 5,
           "Recall@10 (new)": lambda r: r["rank_new"] <= 10,
           "sim(new) - sim(old)": lambda r: r["sim_new"] - r["sim_old"]}


def per_item(rs, langs, f):
    d = collections.defaultdict(list)
    for r in rs:
        if r["langs"] in langs:
            d[r["qid"]].append(f(r))
    return {q: mean(v) for q, v in d.items()}


def contrast(rs, f, A, Bset):
    a, b = per_item(rs, A, f), per_item(rs, Bset, f)
    qs = sorted(set(a) & set(b))
    diffs = [a[q] - b[q] for q in qs]
    rng = random.Random(SEED)
    boots = sorted(mean(rng.choice(diffs) for _ in qs) for _ in range(B))
    obs = mean(diffs)
    p = (sum(abs(mean(d * rng.choice((-1, 1)) for d in diffs)) >= abs(obs) - 1e-12 for _ in range(PERMS)) + 1) / (PERMS + 1)
    return len(qs), mean(a[q] for q in qs), mean(b[q] for q in qs), obs, boots[int(.025 * B)], boots[int(.975 * B) - 1], p


L = ["# Analysis II (retrieval): results", ""]
rows = [["subset", "metric", "contrast", "n", "a", "b", "delta", "ci_low", "ci_high", "p_perm"]]
conds = sorted({r["langs"] for r in recs}, key=lambda x: ["EN-EN-EN", "KO-KO-KO", "EN-KO-EN", "KO-EN-KO", "EN-KO-KO", "KO-EN-EN", "EN-RT-EN"].index(x))
L += [f"Units per haystack: {recs[0]['n_units']}", "", "| condition | rank inversion | Recall@5 | Recall@10 | mean rank (new) | mean rank (old) |", "|---|---|---|---|---|---|"]
for c in conds:
    rs = [r for r in recs if r["langs"] == c]
    L.append(f"| {c} | {100*mean(r['rank_new'] > r['rank_old'] for r in rs):.1f}% | {100*mean(r['rank_new'] <= 5 for r in rs):.1f}% | "
             f"{100*mean(r['rank_new'] <= 10 for r in rs):.1f}% | {mean(r['rank_new'] for r in rs):.1f} | {mean(r['rank_old'] for r in rs):.1f} |")
L += ["", "| subset | metric | contrast | items | A | B | A - B | 95% CI | p (perm.) |", "|---|---|---|---|---|---|---|---|---|"]
tests = [("mismatch - same", MISMATCH, MATCH), ("EN-KO-EN - EN-EN-EN", {"EN-KO-EN"}, {"EN-EN-EN"}), ("KO-EN-KO - KO-KO-KO", {"KO-EN-KO"}, {"KO-KO-KO"})]
if "EN-RT-EN" in conds:
    tests += [("round-trip - EN-EN-EN", {"EN-RT-EN"}, {"EN-EN-EN"}), ("EN-KO-EN - round-trip", {"EN-KO-EN"}, {"EN-RT-EN"})]
if "EN-KO-KO" in conds and "KO-EN-EN" in conds:
    tests += [("mismatch, query=new - same", {"EN-KO-KO", "KO-EN-EN"}, {"KO-KO-KO", "EN-EN-EN"}),
              ("EN-KO-KO - KO-KO-KO", {"EN-KO-KO"}, {"KO-KO-KO"}), ("KO-EN-EN - EN-EN-EN", {"KO-EN-EN"}, {"EN-EN-EN"}),
              ("query in old - query in new", {"EN-KO-EN", "KO-EN-KO"}, {"EN-KO-KO", "KO-EN-EN"})]
for sname, sub in [("PRIMARY: numeric", lambda r: r["kind"] == "numeric"), ("all", lambda r: True)]:
    rs = [r for r in recs if sub(r)]
    for mname, f in METRICS.items():
        for tname, A, Bs in tests:
            n, a, b, d, lo, hi, p = contrast(rs, f, A, Bs)
            sc = 1 if "sim" in mname else 100
            L.append(f"| {sname} | {mname} | {tname} | {n} | {sc*a:.3f} | {sc*b:.3f} | {sc*d:+.3f} | [{sc*lo:+.3f}, {sc*hi:+.3f}] | {p:.3f} |"
                     if sc == 1 else f"| {sname} | {mname} | {tname} | {n} | {a*100:.1f} | {b*100:.1f} | {d*100:+.1f} | [{lo*100:+.1f}, {hi*100:+.1f}] | {p:.3f} |")
            rows.append([sname, mname, tname, n, round(a, 8), round(b, 8), round(d, 8), round(lo, 8), round(hi, 8), round(p, 8)])
open(out_path, "w").write("\n".join(L) + "\n")
with open(out_path.rsplit(".", 1)[0] + ".csv", "w", newline="") as fh:
    csv.writer(fh).writerows(rows)
print("\n".join(L))
