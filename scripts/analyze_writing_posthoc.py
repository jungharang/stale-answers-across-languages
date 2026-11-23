"""POST-HOC analyses for Analysis I (not planned before the run; report as such).

Why: many generations are invalid JSON. Inspection shows the main causes are formatting, not the decision itself:
the model copies memory texts that contain quotation marks without escaping them, uses single quotes
(the Mem0 prompt shows the memory list as a Python repr), or wraps the output in a code fence / list.
  (1) lenient: read the event of the old memory (id 0) with a regex, ignoring JSON syntax errors.
      Undecided if id 0 has no event and the output looks cut off.
  (2) system: what mem0 1.0.11 would store. Invalid JSON -> no change at all -> old memory kept (and new fact lost).
Invalid-cause counts are also reported.

usage: python analyze_writing_posthoc.py results/writing.jsonl results/writing_posthoc.md
"""
import csv, json, re, sys, collections, random

B, PERMS, SEED = 2000, 10000, 0
src, out = sys.argv[1:3]
G = [r for r in map(json.loads, open(src)) if r["mode"] == "gen"]
ORDER = ["EN-EN", "KO-KO", "EN-KO", "KO-EN", "EN-RT"]


def lenient_old(raw):
    segs = re.split(r"""["']id["']\s*:""", raw)[1:]
    for s in segs:
        m = re.match(r"""\s*["']?(\w+)""", s)
        if m and m.group(1) == "0":
            e = re.search(r"""["']event["']\s*:\s*["'](ADD|UPDATE|DELETE|NONE)""", s)
            if e:
                return {"UPDATE": "updated", "DELETE": "deleted"}.get(e.group(1), "kept")
            return None
    tail = raw.strip()
    return "kept" if tail.endswith(("}", "]", "```")) else None


def cause(raw):
    t = raw.strip()
    if not t:
        return "empty"
    if not t.endswith(("}", "]", "```")):
        return "cut off (length limit)"
    if re.search(r"""["']text["']\s*:\s*'""", t):
        return "single-quoted string"
    if t.startswith("```"):
        return "code fence + other error"
    return "unescaped quote / other syntax"


def mean(xs):
    xs = list(xs); return sum(xs) / len(xs) if xs else float("nan")


def contrast(rs, f, A, Bs):
    def per(langs):
        d = collections.defaultdict(list)
        for r in rs:
            if r["langs"] in langs and f(r) is not None:
                d[r["qid"]].append(f(r))
        return {q: mean(v) for q, v in d.items()}
    a, b = per(A), per(Bs)
    qs = sorted(set(a) & set(b))
    diffs = [a[q] - b[q] for q in qs]
    rng = random.Random(SEED)
    boots = sorted(mean(rng.choice(diffs) for _ in qs) for _ in range(B))
    obs = mean(diffs)
    p = (sum(abs(mean(d * rng.choice((-1, 1)) for d in diffs)) >= abs(obs) - 1e-12 for _ in range(PERMS)) + 1) / (PERMS + 1)
    return len(qs), mean(a[q] for q in qs), mean(b[q] for q in qs), obs, boots[int(.025 * B)], boots[int(.975 * B) - 1], p


for r in G:
    r["lenient"] = lenient_old(r["raw"])
    r["system_kept"] = (not r["valid"]) or r["old_state"] == "kept"
METRICS = {"lenient: old kept": lambda r: None if r["lenient"] is None else r["lenient"] == "kept",
           "system: old kept (invalid = no change)": lambda r: r["system_kept"]}
TESTS = [("mismatch - same", {"EN-KO", "KO-EN"}, {"EN-EN", "KO-KO"}), ("EN-KO - EN-EN", {"EN-KO"}, {"EN-EN"}),
         ("KO-EN - KO-KO", {"KO-EN"}, {"KO-KO"}), ("EN-RT - EN-EN", {"EN-RT"}, {"EN-EN"}), ("EN-KO - EN-RT", {"EN-KO"}, {"EN-RT"})]
L = ["# Analysis I (writing): POST-HOC analyses", "", "Not planned before the run. See the docstring of scripts/analyze_writing_posthoc.py.", ""]
rows = [["model", "subset", "metric", "contrast", "n", "a", "b", "delta", "ci_low", "ci_high", "p_perm"]]
for m in sorted({r["model"] for r in G}, key=lambda m: ("1.5B" not in m, "3B" not in m)):
    R = [r for r in G if r["model"] == m]
    inv = [r for r in R if not r["valid"]]
    L += [f"## {m}", "", "Invalid causes: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(cause(r['raw']) for r in inv).most_common()), "",
          "| condition | invalid | lenient: decided | lenient: old kept | lenient: old updated | system: old kept |", "|---|---|---|---|---|---|"]
    for c in ORDER:
        rs = [r for r in R if r["langs"] == c]
        dec = [r for r in rs if r["lenient"] is not None]
        L.append(f"| {c} | {100*mean(not r['valid'] for r in rs):.1f}% | {100*len(dec)/len(rs):.1f}% | {100*mean(r['lenient']=='kept' for r in dec):.1f}% | "
                 f"{100*mean(r['lenient']=='updated' for r in dec):.1f}% | {100*mean(r['system_kept'] for r in rs):.1f}% |")
    L += ["", "| subset | metric | contrast | items | A | B | A - B (pp) | 95% CI | p (perm.) |", "|---|---|---|---|---|---|---|---|---|"]
    for sname, sub in [("numeric (post hoc)", lambda r: r["kind"] == "numeric"), ("all", lambda r: True)]:
        rs = [r for r in R if sub(r)]
        for mn, f in METRICS.items():
            for tn, A, Bs in TESTS:
                n, a, b, d, lo, hi, p = contrast(rs, f, A, Bs)
                L.append(f"| {sname} | {mn} | {tn} | {n} | {100*a:.1f} | {100*b:.1f} | {100*d:+.1f} | [{100*lo:+.1f}, {100*hi:+.1f}] | {p:.3f} |")
                rows.append([m, sname, mn, tn, n] + [round(x, 4) for x in (a, b, d, lo, hi, p)])
    L.append("")
open(out, "w").write("\n".join(L) + "\n")
with open(out.rsplit(".", 1)[0] + ".csv", "w", newline="") as fh:
    csv.writer(fh).writerows(rows)
print("\n".join(L))
