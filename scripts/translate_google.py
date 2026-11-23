"""Translate English text into Korean with the Google Cloud Translation API (v2, Basic).

The same system is used for evidence turns, questions, and distractor sessions,
so that all Korean text shares one kind of machine-translation style.

Steps
  1) count : print how many characters would be sent (no API call, no cost)
  2) run   : translate and save; needs the env var GOOGLE_API_KEY
Results are cached by text, so re-running never pays twice for the same text.

usage:
  python translate_google.py count --items data/ku68.jsonl [--pool data/distractor_pool.json] [--options data/options_en.json]
  python translate_google.py run   --items data/ku68.jsonl [--pool ...] [--options ...] --out data/mt_ko.json
  (add --mock to test the pipeline without calling Google)
"""
import argparse, hashlib, json, os, sys, time, urllib.request

API = "https://translation.googleapis.com/language/translate/v2"
MAX_SEG_CHARS = 4500      # Google recommends <= 5,000 characters per request
MAX_SEGS_PER_CALL = 100   # API limit is 128 segments per request
CACHE = "data/mt_cache.json"


def option_units(options_path):
    out = []
    for q, o in json.load(open(options_path)).items():
        for tag, text in [("new", o["new"]), ("old", o["old"])] + [(f"d{i+1}", d) for i, d in enumerate(o["distractors"])]:
            out.append((f"{q}|opt|{tag}", text))
    return out


def units(items_path, pool_path, options_path=None):
    """Return a list of (unit_id, english_text)."""
    out = []
    for l in open(items_path):
        r = json.loads(l)
        q = r["question_id"]
        out.append((f"{q}|question", r["question"]))
        out.append((f"{q}|old", r["old_evidence"]["content"]))
        out.append((f"{q}|new", r["new_evidence"]["content"]))
    if pool_path:
        for s in json.load(open(pool_path))["sessions"]:
            if s["translate"]:
                for i, t in enumerate(s["turns"]):
                    out.append((f"{s['session_id']}|turn{i}|{t['role']}", t["content"]))
    if options_path:
        out += option_units(options_path)
    return out


def split_long(text):
    """Split text longer than MAX_SEG_CHARS at paragraph or sentence boundaries."""
    if len(text) <= MAX_SEG_CHARS:
        return [text]
    parts, cur = [], ""
    for para in text.split("\n"):
        piece = para + "\n"
        while len(piece) > MAX_SEG_CHARS:          # one huge paragraph: cut at a sentence end
            cut = piece.rfind(". ", 0, MAX_SEG_CHARS) + 1 or MAX_SEG_CHARS
            parts.append(piece[:cut]); piece = piece[cut:]
        if len(cur) + len(piece) > MAX_SEG_CHARS:
            parts.append(cur); cur = ""
        cur += piece
    if cur:
        parts.append(cur)
    parts[-1] = parts[-1].rstrip("\n") if not text.endswith("\n") else parts[-1]
    return [p for p in parts if p]


def google_batch(texts, key, source="en", target="ko"):
    body = json.dumps({"q": texts, "source": source, "target": target, "format": "text"}).encode()
    req = urllib.request.Request(f"{API}?key={key}", data=body, headers={"Content-Type": "application/json"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.load(resp)
            return [t["translatedText"] for t in data["data"]["translations"]]
        except Exception as e:  # rate limit or network: wait and retry
            if attempt == 4:
                raise
            print("  retrying after error:", e); time.sleep(2 ** attempt)


def h(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["count", "run"])
    ap.add_argument("--items", required=True)
    ap.add_argument("--pool")
    ap.add_argument("--options", help="answer options (data/options_en.json)")
    ap.add_argument("--out", default="data/mt_ko.json")
    ap.add_argument("--mock", action="store_true")
    a = ap.parse_args()

    us = units(a.items, a.pool, a.options)
    segs = sorted({s for _, t in us for s in split_long(t)})
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    todo = [s for s in segs if h(s) not in cache]
    total = sum(len(s) for s in segs); new = sum(len(s) for s in todo)
    print(f"units: {len(us)} | unique segments: {len(segs)} | characters: {total:,} (not yet cached: {new:,})")
    print("Google Translation Basic: first 500,000 characters per month are free.")
    if a.mode == "count":
        return

    key = os.environ.get("GOOGLE_API_KEY")
    if not a.mock and not key:
        sys.exit("Set GOOGLE_API_KEY first.")
    batch, size = [], 0
    def flush():
        nonlocal batch, size
        if not batch:
            return
        outs = [f"[KO-MOCK] {s}" for s in batch] if a.mock else google_batch(batch, key)
        for s, o in zip(batch, outs):
            cache[h(s)] = o
        json.dump(cache, open(CACHE, "w"), ensure_ascii=False)
        print(f"  translated {len(cache)} / {len(segs)} segments")
        batch, size = [], 0
    for s in todo:
        if len(batch) >= MAX_SEGS_PER_CALL or size + len(s) > MAX_SEG_CHARS:
            flush()
        batch.append(s); size += len(s)
    flush()

    def join(t):
        # Google may drop a trailing newline, so restore the paragraph break between segments
        segs_t = split_long(t)
        return "".join(cache[h(s)].rstrip("\n") + ("\n" if s.endswith("\n") else "") for s in segs_t)
    result = {uid: join(t) for uid, t in us}
    json.dump({"system": "mock" if a.mock else "google-translate-v2-basic", "target": "ko",
               "translations": result}, open(a.out, "w"), ensure_ascii=False, indent=1)
    print("saved", a.out)


if __name__ == "__main__":
    main()
