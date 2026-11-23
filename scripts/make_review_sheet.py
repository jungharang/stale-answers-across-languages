"""Make the native-speaker review sheet for machine-translated questions and evidence turns.

Only items marked Use=Y in the annotation sheet are included (if the sheet is given);
otherwise items typed 'current' or 'yes_no' by Claude are included.
Distractor sessions are not reviewed (see paper, Section 4).

usage: python make_review_sheet.py data/ku68.jsonl data/mt_ko.json OUT.xlsx [--annotation ANNOT.xlsx]
"""
import argparse, json, re
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

ap = argparse.ArgumentParser()
ap.add_argument("items"); ap.add_argument("mt"); ap.add_argument("out")
ap.add_argument("--annotation"); ap.add_argument("--options", default="data/options_en.json"); ap.add_argument("--suggestions", default="data/claude_suggestions.json")
a = ap.parse_args()

rows = [json.loads(l) for l in open(a.items)]
import os
opts = json.load(open(a.options)) if os.path.exists(a.options) else {}
mt = json.load(open(a.mt))["translations"]
if a.annotation:
    ws = load_workbook(a.annotation, data_only=True)["Items"]
    hdr = [c.value for c in ws[1]]
    qi, ui = hdr.index("question_id"), hdr.index("Use in study? (Y/N)")
    keep = {r[qi] for r in ws.iter_rows(min_row=2, values_only=True) if (r[ui] or "").strip().upper() == "Y"}
else:
    sugg = json.load(open(a.suggestions))
    keep = {q for q, v in sugg.items() if v[0] in ("current", "yes_no")}

F = "Arial"; base = Font(name=F, size=10); head = Font(name=F, size=10, bold=True, color="FFFFFF")
hfill = PatternFill("solid", fgColor="44546A"); yellow = PatternFill("solid", fgColor="FFFF00")
grey = PatternFill("solid", fgColor="EDEDED"); thin = Side(style="thin", color="BFBFBF")
box = Border(left=thin, right=thin, top=thin, bottom=thin); wrap = Alignment(wrap_text=True, vertical="top")

wb = Workbook(); rd = wb.active; rd.title = "README"
for i, t in enumerate([
    "Native-speaker review of machine translation (Google Translate, English -> Korean)",
    "",
    "Fill in the YELLOW column only.",
    "  Korean (reviewed): leave EMPTY if the machine translation is correct and natural.",
    "  Otherwise write the corrected Korean. Keep every fact (numbers, names, dates) exactly as in the English.",
    "  Do not make the Korean more formal or more casual than needed; match a chat message.",
    "Answer options: check that numbers and units are unchanged and that the four options stay parallel in form.",
    "Comment: optional.",
    "",
    "Example: English 'I've tried three different ones recently' / MT '최근에 세 가지 다른 것을 시도했습니다'",
    "         -> Korean (reviewed): '최근에 세 군데 가 봤어요'",
], 1):
    rd.cell(row=i, column=1, value=t).font = Font(name=F, size=10, bold=(i == 1))
rd.column_dimensions["A"].width = 110

ws = wb.create_sheet("Review")
hdr = ["No", "unit_id", "Part", "English", "Korean (machine translation)", "Korean (reviewed)", "Comment"]
for j, (hname, w) in enumerate(zip(hdr, [5, 22, 9, 60, 60, 60, 24]), 1):
    c = ws.cell(row=1, column=j, value=hname); c.font = head; c.fill = yellow if j >= 6 else hfill
    if j >= 6: c.font = Font(name=F, size=10, bold=True)
    c.border = box; ws.column_dimensions[c.column_letter].width = w
r_i = 2; seen = set()
for n, r in enumerate(rows, 1):
    q = r["question_id"]
    if q not in keep:
        continue
    parts = [("question", r["question"], f"{q}|question"), ("old", r["old_evidence"]["content"], f"{q}|old"), ("new", r["new_evidence"]["content"], f"{q}|new")]
    if q in opts:
        o = opts[q]
        parts += [(f"option {t}", text, f"{q}|opt|{t}") for t, text in [("new", o["new"]), ("old", o["old"])] + [(f"d{i+1}", d) for i, d in enumerate(o["distractors"])]]
    for part, en, uid in parts:
        if part.startswith("option") and mt.get(uid) == en:
            continue  # left unchanged by translation (e.g. 25:50), nothing to review
        dup = en in seen; seen.add(en)
        vals = [n, uid, part + (" (dup)" if dup else ""), en, mt.get(uid, "(not translated: run translate_google.py with --options)"), None, "same text as an earlier row" if dup else None]
        for j, v in enumerate(vals, 1):
            c = ws.cell(row=r_i, column=j, value=v); c.font = base; c.alignment = wrap; c.border = box
            c.fill = yellow if j >= 6 else grey
        r_i += 1
ws.freeze_panes = "D2"
wb.save(a.out)
print(f"items: {len(keep)} | rows to review: {r_i - 2} | saved {a.out}")
