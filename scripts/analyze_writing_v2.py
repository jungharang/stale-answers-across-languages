"""Summarize Analysis I (writing) for HW3: memory format x probe kind, plus probe-generation agreement.

Reads one or more result files (e.g. the HW2 file results/writing.jsonl and the HW3 file results/writing_v2.jsonl).
HW2 records have no "fmt"/"probe" fields; they are read as fmt=repr, probe=text-first.

For each model and memory format (repr = mem0 1.0.11 as is, json = lists inserted as JSON):
  - invalid generation rate per condition (planned rule: >= 20% invalid -> probe is primary)
  - gen: share of valid outputs where the old memory is kept (NONE or not mentioned)
  - probe (text-first / event-first): P(old kept) = 1 - P(UPDATE) - P(DELETE)
  - contrasts mismatch - same, per direction, round-trip (bootstrap 95% CI over items, sign-flip permutation p)
  - agreement with gen on valid outputs: probe says "kept" if P(old kept) >= 0.5; 2x2 table, % agreement, Cohen's kappa

usage: python analyze_writing_v2.py results/writing.jsonl results/writing_v2.jsonl --out results/writing_v2_summary.md
"""
import argparse, csv, json, random, collections

B, PERMS, SEED = 2000, 10000, 0
ORDER = ["EN-EN", "KO-KO", "EN-KO", "KO-EN", "EN-RT"]
TESTS = [("mismatch - same", {"EN-KO", "KO-EN"}, {"EN-EN", "KO-KO"}),
         ("EN-KO - EN-EN", {"EN-KO"}, {"EN-EN"}), ("KO-EN - KO-KO", {"KO-EN"}, {"KO-KO"}),
         ("EN-RT - EN-EN", {"EN-RT"}, {"EN-EN"}), ("EN-KO - EN-RT", {"EN-KO"}, {"EN-RT"})]
PROBES = ["text-first", "event-first"]


def mean(xs):
    xs = list(xs); return sum(xs) / len(xs) if xs else float("nan")


def pct(x):
    return "-" if x != x else f"{100*x:.1f}"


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
        return None
    diffs = [a[q] - b[q] for q in qs]
    rng = random.Random(SEED)
    boots = sorted(mean(rng.choice(diffs) for _ in qs) for _ in range(B))
    obs = mean(diffs)
    p = (sum(abs(mean(d * rng.choice((-1, 1)) for d in diffs)) >= abs(obs) - 1e-12 for _ in range(PERMS)) + 1) / (PERMS + 1)
    return len(qs), mean(a[q] for q in qs), mean(b[q] for q in qs), obs, boots[int(.025 * B)], boots[int(.975 * B) - 1], p


def keep_p(r):
    return 1 - r["p_update"] - r["p_delete"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    recs = []
    for fn in a.files:
        for l in open(fn):
            r = json.loads(l)
            r.setdefault("fmt", "repr")
            if r["mode"] == "probe":
                r.setdefault("probe", "text-first")
            recs.append(r)

    L = ["# Analysis I (writing), HW3: memory format x probe kind", "",
         "old kept = the old memory stays unchanged (NONE or not mentioned). Probe 'kept' = P(old kept) >= 0.5.", ""]
    rows = [["model", "fmt", "subset", "measure", "contrast", "n", "a", "b", "delta", "ci_low", "ci_high", "p_perm"]]
    agree_rows = [["model", "fmt", "probe", "n_valid", "both_kept", "both_changed", "gen_changed_probe_kept",
                   "gen_kept_probe_changed", "agreement", "kappa"]]
    models = sorted({r["model"] for r in recs}, key=lambda m: ("1.5B" not in m, "3B" not in m, m))
    for model in models:
        for fmt in ["repr", "json"]:
            R = [r for r in recs if r["model"] == model and r["fmt"] == fmt]
            if not R:
                continue
            gen = [r for r in R if r["mode"] == "gen"]
            conds = [c for c in ORDER if any(r["langs"] == c for r in R)]
            L += [f"## {model} | memory format: {fmt}", ""]
            if gen:
                inv = 1 - mean(r["valid"] for r in gen)
                L += [f"Invalid generations: {pct(inv)}% of {len(gen)} (planned rule: >= 20% -> probe primary)", ""]
            probes_here = [pk for pk in PROBES if any(r["mode"] == "probe" and r["probe"] == pk for r in R)]
            hdr = "| condition | invalid % | gen: old kept % | gen: updated % | gen: deleted % | " + \
                  " | ".join(f"{pk}: P(kept) % | {pk}: mass" for pk in probes_here) + " |"
            L += [hdr, "|" + "---|" * (5 + 2 * len(probes_here))]
            for c in conds:
                g = [r for r in gen if r["langs"] == c]; v = [r for r in g if r["valid"]]
                cells = [c, pct(mean(not r["valid"] for r in g)), pct(mean(r["old_state"] == "kept" for r in v)),
                         pct(mean(r["old_state"] == "updated" for r in v)), pct(mean(r["old_state"] == "deleted" for r in v))]
                for pk in probes_here:
                    p = [r for r in R if r["mode"] == "probe" and r["probe"] == pk and r["langs"] == c]
                    cells += [pct(mean(keep_p(r) for r in p)), f"{mean(r['mass'] for r in p):.2f}" if p else "-"]
                L.append("| " + " | ".join(cells) + " |")

            # agreement between each probe and the valid generations (same item, same condition)
            if gen and probes_here:
                L += ["", "Agreement with generation (valid outputs only):", "",
                      "| probe | n | both kept | both changed | gen changed, probe kept | gen kept, probe changed | agreement | kappa |",
                      "|---|---|---|---|---|---|---|---|"]
                gmap = {(r["qid"], r["langs"]): r["old_state"] == "kept" for r in gen if r["valid"]}
                for pk in probes_here:
                    pmap = {(r["qid"], r["langs"]): keep_p(r) >= .5 for r in R if r["mode"] == "probe" and r["probe"] == pk}
                    ks = [k for k in gmap if k in pmap]
                    if not ks:
                        continue
                    n = len(ks)
                    bk = sum(gmap[k] and pmap[k] for k in ks); bc = sum(not gmap[k] and not pmap[k] for k in ks)
                    gc_pk = sum(not gmap[k] and pmap[k] for k in ks); gk_pc = sum(gmap[k] and not pmap[k] for k in ks)
                    po = (bk + bc) / n
                    pg, pp = mean(gmap[k] for k in ks), mean(pmap[k] for k in ks)
                    pe = pg * pp + (1 - pg) * (1 - pp)
                    kappa = (po - pe) / (1 - pe) if pe < 1 else float("nan")
                    L.append(f"| {pk} | {n} | {bk} | {bc} | {gc_pk} | {gk_pc} | {pct(po)}% | {kappa:.2f} |")
                    agree_rows.append([model, fmt, pk, n, bk, bc, gc_pk, gk_pc, round(po, 4), round(kappa, 4)])

            L += ["", "| subset | measure | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |",
                  "|---|---|---|---|---|---|---|---|---|"]
            measures = [("gen: old kept", gen, lambda r: (r["old_state"] == "kept") if r["valid"] else None)]
            for pk in probes_here:
                measures.append((f"probe {pk}: P(old kept)", [r for r in R if r["mode"] == "probe" and r["probe"] == pk], keep_p))
            for sname, sub in [("PRIMARY: numeric", lambda r: r["kind"] == "numeric"), ("all", lambda r: True)]:
                for mname, pool, f in measures:
                    rs = [r for r in pool if sub(r)]
                    for tname, A, Bs in TESTS:
                        c = contrast(rs, f, A, Bs)
                        if not c:
                            continue
                        n, x, y, d, lo, hi, p = c
                        L.append(f"| {sname} | {mname} | {tname} | {n} | {pct(x)} | {pct(y)} | {100*d:+.1f} | "
                                 f"[{100*lo:+.1f}, {100*hi:+.1f}] | {p:.3f} |")
                        rows.append([model, fmt, sname, mname, tname, n] + [round(z, 8) for z in (x, y, d, lo, hi, p)])
            L.append("")
    open(a.out, "w").write("\n".join(L) + "\n")
    base = a.out.rsplit(".", 1)[0]
    with open(base + ".csv", "w", newline="") as fh:
        csv.writer(fh).writerows(rows)
    with open(base + "_agreement.csv", "w", newline="") as fh:
        csv.writer(fh).writerows(agree_rows)
    print("\n".join(L))


if __name__ == "__main__":
    main()
