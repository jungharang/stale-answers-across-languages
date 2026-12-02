"""Build data/options_num.json: language-neutral (numbers only) answer options for Analysis III (HW3, review W2).

Goal: the four options are the SAME string in the English and the Korean prompt, so option language cannot match
the language of either fact. Rules:
  1. options that are already bare numbers (e.g. "25", "27:12", "5-2") are kept as they are;
  2. a unit shared by all four options is dropped ("9 months" -> "9", "$420" -> "420");
     a unit written with Latin letters/digits in BOTH languages is kept ("70-200mm");
  3. clock times are written in 24-hour form ("6:00 pm" -> "18:00", "7:30 am" -> "07:30");
  4. items whose options mix units (months vs weeks, hours vs minutes) are EXCLUDED, because dropping
     the unit would change the meaning.
Text (non-numeric) items are not included. The table below was written by Claude and checked by the author (2026-11-30).

usage: python scripts/make_options_num.py   (writes data/options_num.json and prints a check table)
"""
import json, re

# qid -> [new, old, d1, d2] for every numeric item whose English options are NOT already bare numbers
MANUAL = {
    "852ce960": ["400,000", "350,000", "375,000", "450,000"],        # $ dropped
    "71315a70": ["10-12", "5-6", "2-3", "15-18"],                    # hours dropped
    "08e075c7": ["9", "6", "4", "12"],                               # months dropped
    "41698283": ["70-200mm", "50mm", "35mm", "85mm"],                # "zoom/prime lens" dropped; mm kept
    "db467c8c": ["9", "6", "3", "12"],                               # months
    "7a87bd0c": ["4", "3", "2", "6"],                                # weeks
    "e61a7584": ["9", "6", "3", "12"],                               # months
    "ed4ddc30": ["20", "30", "10", "25"],                            # dozen
    "0e4e4c46": ["132", "124", "118", "140"],                        # points
    "7e974930": ["420", "350", "300", "480"],                        # $
    "59524333": ["18:00", "19:00", "17:00", "20:00"],                # 6:00 pm ... -> 24-hour
    "cf22b7bf": ["10", "5", "7", "15"],                              # pounds
    "dad224aa": ["07:30", "08:30", "06:30", "09:00"],                # 7:30 am ... -> 24-hour
}
EXCLUDED = {
    "2133c1b5": "mixed units (3 months, 1 month, 6 months, 2 weeks)",
    "cc5ded98": "mixed units (about two hours ... about 30 minutes) and number words",
}
BARE = re.compile(r"^[0-9][0-9.,:\-]*$")


def main():
    opts = json.load(open("data/options_en.json"))
    out, rows = {}, []
    for q, o in opts.items():
        if o["kind"] != "numeric":
            continue
        en = [o["new"], o["old"], *o["distractors"]]
        if q in EXCLUDED:
            rows.append((q, en, None, "EXCLUDED: " + EXCLUDED[q])); continue
        if all(BARE.match(x) for x in en):
            num, how = en, "already bare numbers"
        elif q in MANUAL:
            num, how = MANUAL[q], "manual"
        else:
            raise SystemExit(f"{q}: options {en} are not bare numbers and have no MANUAL entry")
        assert len(set(num)) == 4, (q, num)
        out[q] = {"new": num[0], "old": num[1], "distractors": num[2:], "rule": how}
        rows.append((q, en, num, how))
    json.dump(out, open("data/options_num.json", "w"), ensure_ascii=False, indent=1)
    for q, en, num, how in rows:
        print(f"{q} | {' / '.join(en)}  ->  {' / '.join(num) if num else '-'}  [{how}]")
    print(f"\nwritten data/options_num.json: {len(out)} items ({sum(1 for r in rows if r[2] is None)} excluded)")


if __name__ == "__main__":
    main()
