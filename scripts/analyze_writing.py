"""Summarize Analysis I (writing).

Stale-memory outcome = the old memory stays unchanged after the update step (event NONE, or not mentioned).
  gen   : share of valid outputs where the old memory is kept; also "both kept" (old kept AND new fact stored).
  probe : P(old kept) = 1 - P(UPDATE) - P(DELETE) at the old memory's event slot (4 events renormalized).
Contrasts per model, paired by item: mismatch (EN-KO, KO-EN) - same (EN-EN, KO-KO), each direction, and round-trip.
95% CI: bootstrap over items (B=2000). p: sign-flip permutation (10,000). Planned threshold for a meaningful
difference: 10 percentage points. Planned rule: if >= 20% of a model's generations are invalid, the probe is primary.

usage: python analyze_writing.py results/writing.jsonl results/writing_summary.md
"""
import csv, json, random, sys, collections

B, PERMS, SEED = 2000, 10000, 0
res_path, out_path = sys.argv[1:3]
recs = [json.loads(l) for l in open(res_path)]
ORDER = ["EN-EN", "KO-KO", "EN-KO", "KO-EN", "EN-RT"]


def mean(xs):
    xs = list(xs); return sum(xs) / len(xs) if xs else float("nan")


def contrast(rs, f, A, Bs):
    def per_item(langs):
        d = collections.defaultdict(list)
        for r in rs:
            if r["langs"] in langs:
                v = f(r)
                if v is not None:
                    d[r["qid"]].append(v)
        return {q: mean(v) for q, v in d.items()}
    a, b = per_item(A), per_item(Bs)
    qs = sorted(set(a) & set(b))
    if not qs:
        return 0, *([float("nan")] * 6)
    diffs = [a[q] - b[q] for q in qs]
    rng = random.Random(SEED)
    boots = sorted(mean(rng.choice(diffs) for _ in qs) for _ in range(B))
    obs = mean(diffs)
    p = (sum(abs(mean(d * rng.choice((-1, 1)) for d in diffs)) >= abs(obs) - 1e-12 for _ in range(PERMS)) + 1) / (PERMS + 1)
    return len(qs), mean(a[q] for q in qs), mean(b[q] for q in qs), obs, boots[int(.025 * B)], boots[int(.975 * B) - 1], p


METRICS = {
    "gen: old kept": ("gen", lambda r: (r["old_state"] == "kept") if r["valid"] else None),
    "gen: both kept": ("gen", lambda r: (r["old_state"] == "kept" and r["new_stored"]) if r["valid"] else None),
    "probe: P(old kept)": ("probe", lambda r: 1 - r["p_update"] - r["p_delete"]),
}
TESTS = [("mismatch - same", {"EN-KO", "KO-EN"}, {"EN-EN", "KO-KO"}),
         ("EN-KO - EN-EN", {"EN-KO"}, {"EN-EN"}), ("KO-EN - KO-KO", {"KO-EN"}, {"KO-KO"}),
         ("EN-RT - EN-EN", {"EN-RT"}, {"EN-EN"}), ("EN-KO - EN-RT", {"EN-KO"}, {"EN-RT"})]

L = ["# Analysis I (writing): results", ""]
rows = [["model", "subset", "metric", "contrast", "n", "a", "b", "delta", "ci_low", "ci_high", "p_perm"]]
for model in sorted({r["model"] for r in recs}, key=lambda m: ("1.5B" not in m, "3B" not in m, m)):
    R = [r for r in recs if r["model"] == model]
    conds = [c for c in ORDER if any(r["langs"] == c for r in R)]
    gen = [r for r in R if r["mode"] == "gen"]
    L += [f"## {model}", ""]
    if gen:
        inv = 1 - mean(r["valid"] for r in gen)
        L += [f"Invalid generations: {100*inv:.1f}% of {len(gen)} -> primary measure: {'probe' if inv >= .2 else 'gen'}", ""]
    L += ["| condition | invalid | old kept (gen) | old updated | old deleted | both kept (gen) | P(UPDATE) | P(DELETE) | P(NONE) | P(ADD) | probe mass |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in conds:
        g = [r for r in gen if r["langs"] == c]; v = [r for r in g if r["valid"]]
        p = [r for r in R if r["mode"] == "probe" and r["langs"] == c]
        pct = lambda xs: f"{100*mean(xs):.1f}%" if xs else "-"
        probe_part = (" | ".join(pct([r[k] for r in p]) for k in ["p_update", "p_delete", "p_none", "p_add"])
                      + f" | {mean(r['mass'] for r in p):.2f} |") if p else "- | - | - | - | - |"
        L.append(f"| {c} | {pct([not r['valid'] for r in g])} | {pct([r['old_state']=='kept' for r in v])} | "
                 f"{pct([r['old_state']=='updated' for r in v])} | {pct([r['old_state']=='deleted' for r in v])} | "
                 f"{pct([r['old_state']=='kept' and r['new_stored'] for r in v])} | " + probe_part)
    L += ["", "| subset | metric | contrast | items | A | B | A - B (pp) | 95% CI | p (perm.) |", "|---|---|---|---|---|---|---|---|---|"]
    for sname, sub in [("PRIMARY: numeric", lambda r: r["kind"] == "numeric"), ("all", lambda r: True)]:
        for mname, (mode, f) in METRICS.items():
            rs = [r for r in R if r["mode"] == mode and sub(r)]
            if not rs:
                continue
            for tname, A, Bs in TESTS:
                if not any(r["langs"] in A for r in rs) or not any(r["langs"] in Bs for r in rs):
                    continue
                n, a, b, d, lo, hi, p = contrast(rs, f, A, Bs)
                L.append(f"| {sname} | {mname} | {tname} | {n} | {100*a:.1f} | {100*b:.1f} | {100*d:+.1f} | [{100*lo:+.1f}, {100*hi:+.1f}] | {p:.3f} |")
                rows.append([model, sname, mname, tname, n] + [round(x, 4) for x in (a, b, d, lo, hi, p)])
    L.append("")
open(out_path, "w").write("\n".join(L) + "\n")
with open(out_path.rsplit(".", 1)[0] + ".csv", "w", newline="") as fh:
    csv.writer(fh).writerows(rows)
print("\n".join(L))
