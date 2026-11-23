"""Round-trip arm for Analysis II: translate the reviewed Korean new-fact turns back into English.

usage: GOOGLE_API_KEY=... python translate_back.py data/ko_final.json data/backtrans_en.json [--mock]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from translate_google import google_batch

src, out = sys.argv[1], sys.argv[2]
mock = "--mock" in sys.argv
ko = json.load(open(src))["translations"]
keys = sorted(k for k in ko if k.endswith("|new") and k.count("|") == 1)
texts = [ko[k] for k in keys]
print(f"units: {len(keys)} | characters: {sum(len(t) for t in texts):,}")
key = os.environ.get("GOOGLE_API_KEY")
if not mock and not key:
    sys.exit("Set GOOGLE_API_KEY first.")
res = []
for i in range(0, len(texts), 50):
    b = texts[i:i + 50]
    res += [f"[EN-MOCK] {t}" for t in b] if mock else google_batch(b, key, source="ko", target="en")
json.dump({"system": "mock" if mock else "google-translate-v2-basic ko->en", "translations": dict(zip(keys, res))},
          open(out, "w"), ensure_ascii=False, indent=1)
print("saved", out)
