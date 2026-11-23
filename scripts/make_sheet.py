import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

rows_path, sugg_path, out = sys.argv[1:4]
rows = [json.loads(l) for l in open(rows_path)]
sugg = json.load(open(sugg_path))

F = "Arial"
base = Font(name=F, size=10)
bold = Font(name=F, size=10, bold=True)
head = Font(name=F, size=10, bold=True, color="FFFFFF")
headfill = PatternFill("solid", fgColor="44546A")
yellow = PatternFill("solid", fgColor="FFFF00")
grey = PatternFill("solid", fgColor="EDEDED")
thin = Side(style="thin", color="BFBFBF")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical="top")

wb = Workbook()

# ---------- README ----------
rd = wb.active
rd.title = "README"
lines = [
    ("HW2 annotation sheet: old answers for LongMemEval knowledge-update items", bold),
    ("", base),
    ("What this is", bold),
    ("68 knowledge-update questions from longmemeval_oracle that have exactly two evidence user turns (old fact, then new fact).", base),
    ("Grey columns come from the dataset. Blue columns are Claude's suggestions. Only the YELLOW columns are for you to fill in.", base),
    ("", base),
    ("What to fill in (sheet 'Items', yellow columns)", bold),
    ("L  Old answer (verified): read the old evidence turn (G). Copy Claude's suggestion (J) if it is right, or write the correct one.", base),
    ("M  Use in study? Y or N. Use Y only if the question asks for the CURRENT value and the old turn states a different value.", base),
    ("N  Comment: anything odd you notice (optional).", base),
    ("", base),
    ("Item types (column C, suggested by Claude)", bold),
    ("current      = asks for the current value; old turn gives a different value -> usable", base),
    ("asks_old     = question asks for the PREVIOUS value, so the gold answer is the old fact -> not usable as is", base),
    ("compare      = asks for both values or the direction of change -> not usable as is", base),
    ("yes_no       = yes/no question; only two answer options possible -> decide yourself", base),
    ("no_old_value = old turn does not state a value for the slot -> not usable", base),
    ("", base),
    ("Example of a filled row", bold),
]
for i, (t, f) in enumerate(lines, 1):
    c = rd.cell(row=i, column=1, value=t); c.font = f
ex_r = len(lines) + 1
ex_head = ["Question", "New answer", "Old evidence (excerpt)", "Old answer (verified)", "Use in study?", "Comment"]
ex_val = ["What was my personal best time in the charity 5K run?", "25 minutes and 50 seconds (or 25:50)",
          "...I recently set a personal best time in a charity 5K run with a time of 27:12...", "27:12", "Y", ""]
for j, (h, v) in enumerate(zip(ex_head, ex_val), 1):
    a = rd.cell(row=ex_r, column=j, value=h); a.font = head; a.fill = headfill; a.border = box
    b = rd.cell(row=ex_r + 1, column=j, value=v); b.font = base; b.border = box; b.alignment = wrap
    if j >= 4: b.fill = yellow
rd.column_dimensions["A"].width = 110
for col, w in zip("BCDEF", [24, 50, 22, 14, 20]):
    rd.column_dimensions[col].width = w
note_r = ex_r + 3
rd.cell(row=note_r, column=1, value="Source: longmemeval_oracle.json (LongMemEval, Wu et al., ICLR 2025). Types and suggested old answers were proposed by Claude and must be checked by the author.").font = Font(name=F, size=9, italic=True)

# ---------- Items ----------
ws = wb.create_sheet("Items")
hdr = ["No", "question_id", "Type (Claude)", "Question", "New answer (gold)",
       "Old turn date", "Old evidence turn", "New turn date", "New evidence turn",
       "Suggested old answer (Claude)", "Note (Claude)",
       "Old answer (verified)", "Use in study? (Y/N)", "Comment"]
widths = [5, 12, 13, 38, 24, 11, 60, 11, 60, 24, 34, 24, 12, 24]
for j, (h, w) in enumerate(zip(hdr, widths), 1):
    c = ws.cell(row=1, column=j, value=h)
    c.font = head; c.fill = yellow if j >= 12 else headfill; c.border = box; c.alignment = Alignment(wrap_text=True, vertical="center")
    if j >= 12: c.font = Font(name=F, size=10, bold=True)
    ws.column_dimensions[c.column_letter].width = w
blue = Font(name=F, size=10, color="0000FF")
for i, r in enumerate(rows, 1):
    t, old, note = sugg[r["question_id"]]
    vals = [i, r["question_id"], t, r["question"], r["new_answer"],
            r["old_evidence"]["session_date"][:10], r["old_evidence"]["content"],
            r["new_evidence"]["session_date"][:10], r["new_evidence"]["content"],
            old, note, None, None, None]
    for j, v in enumerate(vals, 1):
        c = ws.cell(row=i + 1, column=j, value=v)
        c.font = blue if j in (3, 10, 11) else base
        c.alignment = wrap; c.border = box
        if j >= 12: c.fill = yellow
        elif j <= 9: c.fill = grey
ws.freeze_panes = "E2"
ws.auto_filter.ref = f"A1:N{len(rows)+1}"
dv = DataValidation(type="list", formula1='"Y,N"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f"M2:M{len(rows)+1}")

# ---------- Summary ----------
sm = wb.create_sheet("Summary")
n = len(rows) + 1
sm["A1"] = "Counts (update automatically as you fill in 'Items')"; sm["A1"].font = bold
sm["A3"] = "Type (Claude)"; sm["B3"] = "Items"
for c in ("A3", "B3"): sm[c].font = head; sm[c].fill = headfill
types = ["current", "asks_old", "compare", "yes_no", "no_old_value"]
for k, t in enumerate(types, 4):
    sm.cell(row=k, column=1, value=t).font = base
    sm.cell(row=k, column=2, value=f'=COUNTIF(Items!$C$2:$C${n},A{k})').font = base
tr = 4 + len(types)
sm.cell(row=tr, column=1, value="Total").font = bold
sm.cell(row=tr, column=2, value=f"=SUM(B4:B{tr-1})").font = bold
sm.cell(row=tr + 2, column=1, value="Marked Use = Y").font = base
sm.cell(row=tr + 2, column=2, value=f'=COUNTIF(Items!$M$2:$M${n},"Y")').font = base
sm.cell(row=tr + 3, column=1, value="Marked Use = N").font = base
sm.cell(row=tr + 3, column=2, value=f'=COUNTIF(Items!$M$2:$M${n},"N")').font = base
sm.cell(row=tr + 4, column=1, value="Old answer still empty").font = base
sm.cell(row=tr + 4, column=2, value=f'=COUNTBLANK(Items!$L$2:$L${n})').font = base
sm.column_dimensions["A"].width = 26; sm.column_dimensions["B"].width = 10

wb.save(out)
print("saved", out)
