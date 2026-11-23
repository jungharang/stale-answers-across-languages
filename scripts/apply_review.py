"""Merge the reviewed Korean into the machine translation.

A non-empty 'Korean (reviewed)' cell replaces the machine translation; an empty cell keeps it.
usage: python apply_review.py data/mt_ko.json review_ko_done.xlsx data/ko_final.json
"""
import json, sys
from openpyxl import load_workbook

mt_path, sheet_path, out_path = sys.argv[1:4]
mt = json.load(open(mt_path))
ws = load_workbook(sheet_path, data_only=True)["Review"]
hdr = [c.value for c in ws[1]]
iu, ir = hdr.index("unit_id"), hdr.index("Korean (reviewed)")
ko = dict(mt["translations"]); changed = 0
for row in ws.iter_rows(min_row=2, values_only=True):
    if row[ir] and str(row[ir]).strip():
        ko[row[iu]] = str(row[ir]).strip(); changed += 1
json.dump({"system": mt["system"] + " + native-speaker review", "reviewed_units": changed, "translations": ko},
          open(out_path, "w"), ensure_ascii=False, indent=1)
print(f"units: {len(ko)} | replaced by review: {changed} | saved {out_path}")
