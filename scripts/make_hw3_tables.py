"""Generate the HW3 LaTeX tables directly from the summary CSV/JSONL files (no hand-typed numbers).
usage: python scripts/make_hw3_tables.py > paper/hw3_tables.tex"""
import csv, json, collections

def rows(fn):
    return list(csv.DictReader(open(fn)))

def fmt(d, lo, hi, p, scale=100, dec=1, bold_p=0.01):
    f = lambda x: (f"{x*scale:+.{dec}f}").replace("-", "$-$")
    s = f"{f(d)} {{\\scriptsize[{f(lo)}, {f(hi)}]}}"
    return s

def pstr(p):
    return "$p<$.001" if p < 0.001 else "$p$=" + f"{p:.3f}".lstrip("0")

def get(R, **kw):
    out = [r for r in R if all(r[k] == v for k, v in kw.items())]
    assert len(out) == 1, (kw, len(out))
    r = out[0]
    return float(r["delta"]), float(r["ci_low"]), float(r["ci_high"]), float(r["p_perm"]), int(r["n"]), float(r["a"]), float(r["b"])

W = rows("results/writing_v2_summary.csv")
Rt = rows("results/retrieval_v2_summary.csv")
Rd = rows("results/reading_v2_summary.csv")
A = rows("results/writing_v2_summary_agreement.csv")
M = {"1.5B": "Qwen/Qwen2.5-1.5B-Instruct", "3B": "Qwen/Qwen2.5-3B-Instruct", "7B": "Qwen/Qwen2.5-7B-Instruct"}

def cell(t, scale=100, dec=1):
    d, lo, hi, p, n, a, b = t
    return fmt(d, lo, hi, p, scale, dec), pstr(p), n

def B(x, p):  # bold when p < .01
    return f"\\textbf{{{x.split(' ')[0]}}} " + " ".join(x.split(' ')[1:]) if p < 0.01 else x

out = []
P = lambda s: out.append(s)

# ---------- Table A: new main table ----------
rt = lambda c, m="rank inversion": get(Rt, subset="PRIMARY: numeric", metric=m, contrast=c)
rd = lambda mod, c, sub="PRIMARY: numeric, filtered", opt="lang", dates="pooled": get(Rd, model=M[mod], options=opt, subset=sub, dates=dates, contrast=c)
wr = lambda c, meas="gen: old kept", fmt_="json": get(W, model=M["7B"], fmt=fmt_, subset="PRIMARY: numeric", measure=meas, contrast=c)
P(r"% ===== Table A (replaces Table 2): main results with the question-language conditions =====")
P(r"\begin{table*}[!t]")
P(r"\centering\small")
P(r"\setlength{\tabcolsep}{4pt}")
P(r"\resizebox{\textwidth}{!}{%")
P(r"\begin{tabular}{lccc}")
P(r"\toprule")
P(r" & \multicolumn{2}{c}{Mismatch $-$ same} & \\")
P(r"\cmidrule(lr){2-3}")
P(r"Stage (measure) & question in \emph{old} fact's language & question in \emph{new} fact's language & question old $-$ question new \\")
P(r"\midrule")
def row(name, t1, t2, t3):
    cs = [cell(t) for t in (t1, t2, t3)]
    P(name + " & " + " & ".join(B(c[0], t[3]) for c, t in zip(cs, (t1, t2, t3))) + r" \\")
row(r"II Retrieval (rank inversion)", rt("mismatch - same"), rt("mismatch, query=new - same"), rt("query in old - query in new"))
for mod in ["1.5B", "3B", "7B"]:
    row(f"III Reading, {mod} (stale rate)", rd(mod, "mismatch, query=old - same"), rd(mod, "mismatch, query=new - same"), rd(mod, "query=old - query=new"))
P(r"\midrule")
t = wr("mismatch - same"); t2 = wr("EN-KO - EN-RT"); t3 = wr("EN-RT - EN-EN")
c1, c2, c3 = cell(t), cell(t2), cell(t3)
P(r"\multicolumn{4}{l}{\emph{Writing has no question.} Qwen2.5-7B, JSON memory list, generation ($P$(old kept), $n=41$):} \\")
P(f"\\quad mismatch $-$ same: {c1[0]}, {c1[1]} & \\multicolumn{{3}}{{l}}{{\\EN-\\KO\\ $-$ \\EN-RT: {c2[0]}, {c2[1]}; \\quad \\EN-RT $-$ \\EN-\\EN: {c3[0]}, {c3[1]}}} \\\\")
P(r"\bottomrule")
P(r"\end{tabular}}")
P(r"\caption{Primary results on numeric items (percentage points; 95\% bootstrap CI). Positive values mean more stale behavior. Retrieval and reading conditions are old--new--question. ``Question in old fact's language'' is the HW2 design (\EN-\KO-\EN, \KO-\EN-\KO\ vs.\ \EN-\EN-\EN, \KO-\KO-\KO); ``question in new fact's language'' compares \EN-\KO-\KO\ and \KO-\EN-\EN\ with the same-language condition in the same question language (\KO-\KO-\KO, \EN-\EN-\EN). Reading pools both date conditions over comprehension-filtered items. Bold: $p<0.01$.}")
P(r"\label{tab:main}")
P(r"\end{table*}")
P("")

# ---------- Table B: writing, memory format and probes ----------
P(r"% ===== Table B (new): writing with the JSON memory list; probes vs. generation =====")
P(r"\begin{table*}[!t]")
P(r"\centering\small")
P(r"\setlength{\tabcolsep}{4pt}")
P(r"\resizebox{\textwidth}{!}{%")
P(r"\begin{tabular}{lccc}")
P(r"\toprule")
inv = {}
for mod in M:
    for f in ["repr", "json"]:
        g = [json.loads(l) for l in open("results/writing.jsonl" if f == "repr" else "results/writing_v2.jsonl")]
        g = [r for r in g if r["model"] == M[mod] and r["mode"] == "gen" and r.get("fmt", "repr") == f]
        inv[mod, f] = 100 * sum(not r["valid"] for r in g) / len(g)
P(r" & 1.5B & 3B & 7B (4-bit) \\")
P(r"\midrule")
P(r"Invalid generations, mem0 format (HW2) & " + " & ".join(f"{inv[m,'repr']:.1f}\\%" for m in M) + r" \\")
P(r"Invalid generations, JSON memory list & " + " & ".join(f"{inv[m,'json']:.1f}\\%" for m in M) + r" \\")
P(r"\midrule")
P(r"\multicolumn{4}{l}{\emph{Qwen2.5-7B, JSON memory list, numeric items: mismatch $-$ same (pp)}} \\")
P(r"Measure & mismatch $-$ same & \EN-\KO\ $-$ \EN-\EN & \KO-\EN\ $-$ \KO-\KO \\")
for meas, name in [("gen: old kept", "Generation (primary)"), ("probe text-first: P(old kept)", "Probe, text first (HW2)"), ("probe event-first: P(old kept)", "Probe, event first (new)")]:
    cs = [cell(wr(c, meas)) for c in ["mismatch - same", "EN-KO - EN-EN", "KO-EN - KO-KO"]]
    P(name + " & " + " & ".join(f"{c[0]}, {c[1]}" for c in cs) + r" \\")
P(r"\midrule")
P(r"\multicolumn{4}{l}{\emph{Qwen2.5-7B: agreement of each probe with valid generations (probe ``kept'' if $P$(old kept) $\geq 0.5$)}} \\")
P(r"Probe (memory format) & agreement ($\kappa$) & gen changed, probe kept & gen kept, probe changed \\")
for f, fname in [("repr", "mem0 format"), ("json", "JSON")]:
    for pk, pname in [("text-first", "text first"), ("event-first", "event first")]:
        a = [r for r in A if r["model"] == M["7B"] and r["fmt"] == f and r["probe"] == pk][0]
        P(f"{pname} ({fname}, $n$={a['n_valid']}) & {100*float(a['agreement']):.1f}\\% ({float(a['kappa']):.2f}) & {a['gen_changed_probe_kept']} & {a['gen_kept_probe_changed']} \\\\")
P(r"\bottomrule")
P(r"\end{tabular}}")
P(r"\caption{Analysis I (writing) after review. The JSON memory list replaces the Python-style list in the otherwise unchanged Mem0~1.0.11 prompt. 1.5B and 3B keep the old memory in $\geq$97\% of valid generations in every condition, so no contrast is informative for them. The text-first probe copies the old memory text before the event field and leans toward ``kept''; the event-first probe leans toward ``changed''; generation lies between them.}")
P(r"\label{tab:writing2}")
P(r"\end{table*}")
P("")

# ---------- Table C: retrieval new conditions ----------
P(r"% ===== Table C (add to Table 4/retrieval): new rows and contrasts =====")
P(r"% add to the top block of tab:retrieval (all 49 items):")
cond = {}
for l in open("results/retrieval_v2_summary.md"):
    if l.startswith("| EN-") or l.startswith("| KO-"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        cond[c[0]] = c[1:]
for c in ["EN-KO-KO", "KO-EN-EN"]:
    v = cond[c]; nm = c.replace("EN", "\\EN").replace("KO", "\\KO")
    P(f"{nm} & {v[0].rstrip('%')} & {v[1].rstrip('%')} & {v[2].rstrip('%')} & {v[3]} & {v[4]} \\\\")
P(r"% add to the paired-contrast block (numeric items, n=41):")
for c, nm in [("mismatch, query=new - same", r"Mismatch, question = new $-$ same"), ("EN-KO-KO - KO-KO-KO", r"\EN-\KO-\KO\ $-$ \KO-\KO-\KO"), ("KO-EN-EN - EN-EN-EN", r"\KO-\EN-\EN\ $-$ \EN-\EN-\EN"), ("query in old - query in new", r"Question old $-$ question new")]:
    a = cell(rt(c)); s_ = cell(rt(c, "sim(new) - sim(old)"), scale=1, dec=3)
    P(f"{nm} & \\multicolumn{{2}}{{c}}{{{a[0].replace(chr(92)+'scriptsize','').replace('{','').replace('}','')}, {a[1]}}} & & \\multicolumn{{2}}{{c}}{{{s_[0].replace(chr(92)+'scriptsize','').replace('{','').replace('}','')}, {s_[1]}}} \\\\")
P("")

# ---------- Table D: reading new conditions ----------
P(r"% ===== Table D (new): reading, question language and number-only options =====")
P(r"\begin{table*}[!t]")
P(r"\centering\small")
P(r"\setlength{\tabcolsep}{3pt}")
P(r"\begin{tabular}{llccc}")
P(r"\toprule")
P(r"Options & Contrast (numeric, filtered, pooled) & 1.5B & 3B & 7B (4-bit) \\")
P(r"\midrule")
for opt, oname, sub in [("lang", "In question language", "PRIMARY: numeric, filtered"), ("num", "Numbers only", "numeric (num options), filtered")]:
    first = True
    for c, nm in [("mismatch, query=old - same", r"Mismatch, question = old $-$ same"), ("mismatch, query=new - same", r"Mismatch, question = new $-$ same"), ("EN-KO-KO - KO-KO-KO", r"\EN-\KO-\KO\ $-$ \KO-\KO-\KO"), ("KO-EN-EN - EN-EN-EN", r"\KO-\EN-\EN\ $-$ \EN-\EN-\EN"), ("query=old - query=new", r"Question old $-$ question new")]:
        cs = [cell(rd(m, c, sub, opt)) for m in ["1.5B", "3B", "7B"]]
        ts = [rd(m, c, sub, opt) for m in ["1.5B", "3B", "7B"]]
        P((oname if first else "") + " & " + nm + " & " + " & ".join(B(x[0], t[3]) for x, t in zip(cs, ts)) + r" \\")
        first = False
    if opt == "lang":
        P(r"\addlinespace")
n_num = {m: rd(m, "mismatch, query=old - same", "numeric (num options), filtered", "num")[4] for m in M}
n_lang = {m: rd(m, "mismatch, query=old - same")[4] for m in M}
P(r"\bottomrule")
P(r"\end{tabular}")
P(f"\\caption{{Reading: stale-rate contrasts (pp, 95\\% CI) with the question in the old or in the new fact's language. Numbers-only options are the same string in both languages (e.g., ``9'', ``18:00''); 39 numeric items, two with mixed units excluded. Items after the comprehension filter: {n_lang['1.5B']}/{n_lang['3B']}/{n_lang['7B']} (question-language options), {n_num['1.5B']}/{n_num['3B']}/{n_num['7B']} (numbers only). The four HW2 conditions in the first block reuse the HW2 run; all six conditions in the second block come from the HW3 run. Bold: $p<0.01$.}}")
P(r"\label{tab:reading2}")
P(r"\end{table*}")
print("\n".join(out))
