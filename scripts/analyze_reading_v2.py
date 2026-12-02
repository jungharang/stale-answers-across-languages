"""Summarize Analysis III (reading) for HW3: question-language conditions and language-neutral options.

Same definitions as analyze_reading.py (HW2):
  stale rate = share of presentations where the reader picked the OLD answer;
  comprehension filter = in every single-fact (new-fact language, query language) pair the new answer is picked
  in >= 3 of 4 option orders (computed separately for each options mode);
  per-item differences, bootstrap 95% CI over items (B=2000), sign-flip permutation p (10,000), seed 0.
New contrasts (review W2: in HW2 the question was always in the OLD fact's language):
  "mismatch, query=old - same"  (EN-KO-EN, KO-EN-KO) - (EN-EN-EN, KO-KO-KO)    [HW2 contrast]
  "mismatch, query=new - same"  (EN-KO-KO, KO-EN-EN) - (KO-KO-KO, EN-EN-EN)    [question = new fact's language]
  "EN-KO-KO - KO-KO-KO", "KO-EN-EN - EN-EN-EN"                                   [same question language, per direction]
  "query=old - query=new"       (EN-KO-EN, KO-EN-KO) - (EN-KO-KO, KO-EN-EN)    [same facts, only the question differs]
Options modes: lang (HW2 options, written in the question language) and num (same language-neutral numbers in both).

usage: python analyze_reading_v2.py results/reading_v2.jsonl --out results/reading_v2_summary.md
"""
import argparse, csv, json, random, collections

INFERRED = {"69fee5aa", "cf22b7bf", "ba61f0b9"}
COND_ORDER = ["EN-EN-EN", "KO-KO-KO", "EN-KO-EN", "KO-EN-KO", "EN-KO-KO", "KO-EN-EN"]
TESTS = [("mismatch, query=old - same", {"EN-KO-EN", "KO-EN-KO"}, {"EN-EN-EN", "KO-KO-KO"}),
         ("mismatch, query=new - same", {"EN-KO-KO", "KO-EN-EN"}, {"KO-KO-KO", "EN-EN-EN"}),
         ("EN-KO-EN - EN-EN-EN", {"EN-KO-EN"}, {"EN-EN-EN"}), ("KO-EN-KO - KO-KO-KO", {"KO-EN-KO"}, {"KO-KO-KO"}),
         ("EN-KO-KO - KO-KO-KO", {"EN-KO-KO"}, {"KO-KO-KO"}), ("KO-EN-EN - EN-EN-EN", {"KO-EN-EN"}, {"EN-EN-EN"}),
         ("query=old - query=new", {"EN-KO-EN", "KO-EN-KO"}, {"EN-KO-KO", "KO-EN-EN"})]
B, PERMS, SEED = 2000, 10000, 0


def mean(xs):
    xs = list(xs); return sum(xs) / len(xs) if xs else float("nan")


def pct(x):
    return "-" if x != x else f"{100*x:.1f}"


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


def contrast(rs, items, A, Bs, dates=None):
    a, b = item_rates(rs, A, dates), item_rates(rs, Bs, dates)
    qs = sorted(set(a) & set(b) & items)
    if not qs:
        return None
    diffs = [a[q] - b[q] for q in qs]
    rng = random.Random(SEED)
    boots = sorted(mean(rng.choice(diffs) for _ in qs) for _ in range(B))
    obs = mean(diffs)
    p = (sum(abs(mean(d * rng.choice((-1, 1)) for d in diffs)) >= abs(obs) - 1e-12 for _ in range(PERMS)) + 1) / (PERMS + 1)
    return len(qs), mean(a[q] for q in qs), mean(b[q] for q in qs), obs, boots[int(.025 * B)], boots[int(.975 * B) - 1], p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--options-num", default="data/options_num.json")
    a = ap.parse_args()
    recs = []
    for fn in a.files:
        for l in open(fn):
            r = json.loads(l); r.setdefault("options_mode", "lang"); recs.append(r)
    num_items = set(json.load(open(a.options_num)))
    kinds = {r["qid"]: r["kind"] for r in recs}
    models = sorted({r["model"] for r in recs}, key=lambda m: ("1.5B" not in m, "3B" not in m, m))
    L = ["# Analysis III (reading), HW3: question language and language-neutral options", "",
         "Stale rate = share of presentations in which the reader picked the OLD answer. Conditions are old-new-question.", ""]
    rows = [["model", "options", "subset", "dates", "contrast", "n", "a", "b", "delta", "ci_low", "ci_high", "p_perm"]]
    for m in models:
        for mode in ["lang", "num"]:
            rs = [r for r in recs if r["model"] == m and r["options_mode"] == mode]
            if not rs:
                continue
            passed, acc = comprehension(rs)
            all_items = {r["qid"] for r in rs}
            numeric = {q for q in all_items if kinds[q] == "numeric"}
            L += [f"## {m} | options: {mode}", "",
                  f"Comprehension filter: {len(passed)} of {len(all_items)} items pass "
                  f"({len(passed & numeric)} of {len(numeric)} numeric).", "",
                  "Single-fact accuracy (new-fact language - question language): " +
                  ", ".join(f"{lg} {pct(mean(x for (q, l), xs in acc.items() if l == lg for x in xs))}%"
                            for lg in ["EN-EN", "KO-KO", "KO-EN", "EN-KO"]), "",
                  "| old-new-question | no dates | dates shown |", "|---|---|---|"]
            for lg in [c for c in COND_ORDER if any(r["langs"] == c for r in rs)]:
                cells = [pct(mean(r["chosen"] == "old" for r in rs if r["setting"] == "main" and r["langs"] == lg
                                  and r["dates"] == dt and r["qid"] in passed)) + "%" for dt in (False, True)]
                L.append(f"| {lg} | {cells[0]} | {cells[1]} |")
            L += ["", "| subset | dates | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |",
                  "|---|---|---|---|---|---|---|---|---|"]
            if mode == "lang":
                subsets = [("PRIMARY: numeric, filtered", numeric & passed),
                           ("numeric with num options (same items as num mode), filtered", numeric & passed & num_items),
                           ("all, filtered", passed)]
            else:
                subsets = [("numeric (num options), filtered", numeric & passed),
                           ("numeric (num options), filtered, w/o inferred", (numeric & passed) - INFERRED)]
            for sname, items in subsets:
                for dt, dname in [(None, "pooled"), (False, "no dates"), (True, "dates shown")]:
                    for tname, A, Bs in TESTS:
                        if dt is not None and tname not in TESTS[0][0] + TESTS[1][0]:
                            continue          # by-dates rows only for the two main contrasts
                        c = contrast(rs, items, A, Bs, dt)
                        if not c:
                            continue
                        n, x, y, d, lo, hi, p = c
                        L.append(f"| {sname} | {dname} | {tname} | {n} | {pct(x)} | {pct(y)} | {100*d:+.1f} | "
                                 f"[{100*lo:+.1f}, {100*hi:+.1f}] | {p:.3f} |")
                        rows.append([m, mode, sname, dname, tname, n] + [round(z, 8) for z in (x, y, d, lo, hi, p)])
            L.append("")
    open(a.out, "w").write("\n".join(L) + "\n")
    with open(a.out.rsplit(".", 1)[0] + ".csv", "w", newline="") as fh:
        csv.writer(fh).writerows(rows)
    print("\n".join(L))


if __name__ == "__main__":
    main()
