# Stale Answers Across Languages (code and data)

Code, data, and results for the paper *Stale Answers Across Languages: When Korean and English Facts Conflict, LLM Memory Follows the Question's Language* (CSE4057; HW2, revised in HW3).
We vary the language of an old fact, a new fact, and the question, and measure separately whether a memory pipeline keeps or returns the old fact at writing (Analysis I), retrieval (II), and reading (III).

## Quick start: reproduce the paper tables from the saved results (CPU, seconds)

```bash
pip install -r requirements.txt
# HW3 (revised paper)
python scripts/analyze_writing_v2.py results/writing.jsonl results/writing_v2.jsonl --out results/writing_v2_summary.md
python scripts/analyze_retrieval.py  results/retrieval_v2.jsonl results/retrieval_v2_summary.md
python scripts/analyze_reading_v2.py results/reading_v2.jsonl --out results/reading_v2_summary.md
python scripts/make_hw3_tables.py > paper/hw3_tables.tex                                  # Tables 2, 5, 8 + new rows of Table 6
# HW2 analyses (still used for Tables 3, 4, 7, 9, 10, 11 and Figure 2)
python scripts/analyze_writing.py   results/writing.jsonl   results/writing_summary.md
python scripts/analyze_writing_posthoc.py results/writing.jsonl results/writing_posthoc.md
python scripts/analyze_retrieval.py results/retrieval.jsonl results/retrieval_summary.md
python scripts/analyze_reading.py   results/reading.jsonl   results/reading_summary.md
python scripts/fact_order.py        results/reading.jsonl   results/reading_fact_order.md
python scripts/examples.py
```

| Paper (HW3 version) | Script | Output |
|---|---|---|
| Table 2 (main results) | `make_hw3_tables.py` (from the three `*_v2_summary` files) | `paper/hw3_tables.tex`, Table A |
| Table 3 (7B event probabilities, Mem0 format) | `analyze_writing.py` | condition table, Qwen2.5-7B |
| Table 4 (writing, Mem0 format) | `analyze_writing.py` | `results/writing_summary.md` |
| Table 5 (writing, JSON format, probes vs. generation) | `analyze_writing_v2.py`, `make_hw3_tables.py` | `results/writing_v2_summary.md`, Table B |
| Table 6 (retrieval, 7 conditions) | `analyze_retrieval.py` on `retrieval_v2.jsonl` | `results/retrieval_v2_summary.md` |
| Table 7 (reading by subset), Figure 2 | `analyze_reading.py` | `results/reading_summary.md` |
| Table 8 (reading, question language, numbers-only options) | `analyze_reading_v2.py`, `make_hw3_tables.py` | `results/reading_v2_summary.md`, Table D |
| Table 9 (fact order) | `fact_order.py` | `results/reading_fact_order.md` |
| Table 10 (examples) | `examples.py` | printed |
| Table 11 (post hoc writing) | `analyze_writing_posthoc.py` | `results/writing_posthoc.md` |

Table numbers follow the HW3 version of the paper; check them against the final PDF.

## Environment and seeds

- Experiments ran on Kaggle notebooks (GPU T4 x2; HW2: Kaggle Python image of 2026-11-03; HW3: latest image on 2026-11-30), fp16, SDPA attention. The 7B model is loaded in 4-bit (bitsandbytes nf4).
- Packages: see `requirements.txt`. The HW2 runs did not record exact versions. The HW3 runs saved them in `results/pip_freeze_read_retr.txt` and `results/pip_freeze_writing.txt`: Python 3.13.16, torch 2.11.0+cu130, transformers 5.20.2, sentence-transformers 5.7.0, bitsandbytes 0.50.2, accelerate 1.15.0. The HW2 retrieval results were reproduced exactly in the HW3 run.
- Seeds: generation and probes use greedy decoding with seed 0; the distractor pool uses seed 13; bootstrap (2,000 resamples) and permutation tests (10,000) use seed 0; examples use seed 0.
- Models: `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-3B-Instruct`, `Qwen/Qwen2.5-7B-Instruct` (4-bit), `BAAI/bge-m3`.
- To rerun the experiments, prepare the data first (next section), then use the commands in the analysis sections (GPU needed for Analyses I and III).

## Data preparation

Download `longmemeval_oracle.json` from the LongMemEval Hugging Face page and `longmemeval_s_cleaned.json` from
`https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/main/longmemeval_s_cleaned.json`
into `data/`. Only the non-evidence sessions of LongMemEval_S are used, as distractors.

| Step | Command | Output |
|---|---|---|
| 1. Extract the 68 two-evidence knowledge-update items | `python scripts/extract_ku.py data/longmemeval_oracle.json data/ku68.jsonl` | `data/ku68.jsonl` |
| 2. Annotation sheet for old answers | `python scripts/make_sheet.py data/ku68.jsonl data/claude_suggestions.json data/HW2_old_answer_annotation.xlsx` | `data/HW2_old_answer_annotation.xlsx` |
| 3. Fixed distractor pool (40 sessions, seed 13, half translated) | `python scripts/build_distractor_pool.py data/longmemeval_s_cleaned.json data/ku68.jsonl data/distractor_pool.json` | `data/distractor_pool.json` |
| 4. Count characters to translate (free, no API call) | `python scripts/translate_google.py count --items data/ku68.jsonl --pool data/distractor_pool.json --options data/options_en.json` | printed count |
| 5. Machine translation EN->KO (Google Cloud Translation v2 Basic) | `GOOGLE_API_KEY=... python scripts/translate_google.py run --items data/ku68.jsonl --pool data/distractor_pool.json --options data/options_en.json --out data/mt_ko.json` | `data/mt_ko.json`, `data/mt_cache.json` |
| 6. Review sheet for the translation | `python scripts/make_review_sheet.py data/ku68.jsonl data/mt_ko.json data/review_ko.xlsx --annotation data/HW2_old_answer_annotation.xlsx` | `data/review_ko.xlsx` |
| 7. Apply the review (fill in `data/review_ko.xlsx` and save it as `data/review_ko_done.xlsx` first) | `python scripts/apply_review.py data/mt_ko.json data/review_ko_done.xlsx data/ko_final.json` | `data/ko_final.json` |
| 8. Round-trip control: reviewed Korean new fact back to English (needed for the EN-RT condition in Analyses I and II) | `GOOGLE_API_KEY=... python scripts/translate_back.py data/ko_final.json data/backtrans_en.json` | `data/backtrans_en.json` |

Never commit the API key. In a Kaggle or Colab notebook, store it as a secret named `GOOGLE_API_KEY`.

## Data provenance

- `data/ku68.jsonl`: the 68 knowledge-update items of the LongMemEval oracle split whose evidence is exactly two utterances (old value, new value).
- `data/claude_suggestions.json`: an item type and an old answer suggested by Claude for each candidate item.
- `data/HW2_old_answer_annotation.xlsx`: the suggestions above; the author checked every suggested old answer against the original evidence utterances and decided which items to use (49 items marked Use = Y: 41 numeric, 8 text). Three yes/no items and items that do not ask for the current value are excluded.
- `data/options_en.json`: four answer options per candidate item (new, old, two distractors), suggested by Claude; distractors were checked not to appear in the evidence turns. `kind` is `numeric`, `text`, or `yes_no`; `yes_no` items are not used in the analyses.
- `data/ko_final.json`: Google Cloud Translation v2 output (`data/mt_ko.json`) with 67 edits from the review sheet (`data/review_ko_done.xlsx`). Claude reviewed the machine translation of the evidence utterances and options and made the edits (unit conversions, wrong brand names, and number formats); the author, a native Korean speaker, checked these edits.

- `data/backtrans_en.json`: round-trip English (EN->KO->EN) of the reviewed Korean new facts, from the same translation system.

Use of AI tools in this project (data preparation, translation review, scripts, and writing) is described in Appendix B of the paper.

## Analysis III (reading)

Requires a GPU (Kaggle T4), `transformers`, `accelerate`, and `bitsandbytes` (7B only). Seed 0; no sampling.

| Step | Command |
|---|---|
| Show one prompt per condition | `python scripts/run_reading.py --model X --setting main --out /dev/null --limit 1 --show-prompt` |
| Comprehension filter (single fact) | `python scripts/run_reading.py --model Qwen/Qwen2.5-1.5B-Instruct --setting single --out results/reading.jsonl` |
| Main conditions | `python scripts/run_reading.py --model Qwen/Qwen2.5-1.5B-Instruct --setting main --out results/reading.jsonl` |
| 7B | add `--load-4bit` |
| Summary tables | `python scripts/analyze_reading.py results/reading.jsonl results/reading_summary.md` |
| Fact-order table | `python scripts/fact_order.py results/reading.jsonl results/reading_fact_order.md` |
| Examples table (random item and failure cases, seed 0) | `python scripts/examples.py` |

Per model: 784 single-fact prompts (49 items x 4 language combinations x 4 option orders) + 3,136 main prompts (49 items x 4 language conditions x 2 date conditions x 2 fact orders x 4 option orders).

## Analysis I (writing)

Same GPU setup as Analysis III. Greedy decoding, seed 0. Needs `data/backtrans_en.json` (Data preparation, step 8) for the EN-RT condition.
The update prompt is copied verbatim from mem0ai 1.0.11 (`scripts/mem0_update_prompt.py`, Apache-2.0); 1.0.11 is the last Mem0 release whose `add()` uses the ADD/UPDATE/DELETE/NONE update step (2.x is ADD-only).

| Step | Command |
|---|---|
| Show one prompt | `python scripts/run_writing.py --model X --out /dev/null --show-prompt` |
| Event probabilities (fast) | `python scripts/run_writing.py --model Qwen/Qwen2.5-1.5B-Instruct --mode probe --out results/writing.jsonl` |
| Full generation | `python scripts/run_writing.py --model Qwen/Qwen2.5-1.5B-Instruct --mode gen --out results/writing.jsonl` |
| 7B | add `--load-4bit` |
| Summary tables | `python scripts/analyze_writing.py results/writing.jsonl results/writing_summary.md` |
| Post hoc (not planned): lenient parse, system-level outcome, invalid causes | `python scripts/analyze_writing_posthoc.py results/writing.jsonl results/writing_posthoc.md` |

Memory = old evidence turn (id 0) + 2 fixed distractor user turns from the pool (one English, one Korean); new fact = new evidence turn.
Conditions (old memory - new fact): EN-EN, KO-KO, EN-KO, KO-EN, EN-RT. 245 prompts per model and mode.
Outcome: the old memory is kept unchanged (stale) vs. updated/deleted, applied as mem0 1.0.11 applies the JSON.

## Analysis II (retrieval)

Requires `sentence-transformers` (GPU optional; Kaggle T4 used). No sampling, so results are deterministic up to fp16 rounding.

| Step | Command |
|---|---|
| Retrieval ranks (bge-m3) | `python scripts/run_retrieval.py --out results/retrieval.jsonl` |
| Summary tables | `python scripts/analyze_retrieval.py results/retrieval.jsonl results/retrieval_summary.md` |

Haystack per item: 466 distractor turns (240 English, 226 Korean) from a fixed pool of 40 LongMemEval_S sessions (20 English, 20 machine-translated into Korean; `data/distractor_pool.json`, seed 13) plus the item's old and new evidence turns = 468 units. The query is the question.
Conditions (old-new-query): EN-EN-EN, KO-KO-KO, EN-KO-EN, KO-EN-KO, and EN-RT-EN (uses `data/backtrans_en.json`; skipped if the file is missing).
Metrics: rank inversion (new fact ranked below old fact), Recall@5/10 of the new fact, sim(new) - sim(old).

## Licenses and third-party material

- LongMemEval (Wu et al., ICLR 2025) is released under the MIT License. `data/ku68.jsonl` (68 candidate items, 49 used), `data/distractor_pool.json` (40 LongMemEval_S sessions), and the translations in `data/mt_ko.json`, `data/ko_final.json`, and `data/backtrans_en.json` contain or translate LongMemEval text. Its license notice is in `THIRD_PARTY_NOTICES.md`.
- `scripts/mem0_update_prompt.py` is copied without changes from mem0ai 1.0.11 (Apache License 2.0); see `THIRD_PARTY_NOTICES.md`.

## HW3 additions (revision after review)

New experiments answering the review (all HW2 code paths and files are unchanged; new results go to `*_v2` files).

| Review point | What was added | Script / option | Output |
|---|---|---|---|
| W1: the writing probe copies the old text first (biased toward keeping it); many invalid outputs | memory list and new facts inserted as JSON instead of Python `str()`; a probe that asks for `"event"` before any text (`event-first`); agreement between each probe and the generations | `run_writing.py --memory-format json --probe both`, `run_writing.py --memory-format repr --probe event-first --mode probe`, `analyze_writing_v2.py` | `results/writing_v2.jsonl`, `writing_v2_summary.md`, `writing_v2_summary_agreement.csv` |
| W2: the question was always in the old fact's language | conditions EN-KO-KO and KO-EN-EN (question in the new fact's language), in retrieval and reading | `run_retrieval.py` (7 conditions), `run_reading.py` (6 main conditions) | `results/retrieval_v2.jsonl`, `results/reading_v2.jsonl` |
| W2: option language could match one fact | numbers-only options, identical in both languages (39 numeric items; 2 excluded for mixed units) | `make_options_num.py` -> `data/options_num.json`; `run_reading.py --options-mode num`; `analyze_reading_v2.py` | `results/reading_v2.jsonl` (keys end in `\|num`) |
| Exact package versions | `pip freeze` saved at the start of each Kaggle run | notebooks | `results/pip_freeze_*.txt` |

Notes
- `--memory-format json` is a deviation from mem0 1.0.11 (which inserts Python `str()` of the lists); it tests whether the invalid outputs drive the HW2 writing result. The prompt text is otherwise verbatim.
- The `event-first` probe does not copy the old memory text, but it asks for the fields in an order the prompt's example does not use; the `mass` column (probability on the four event tokens before renormalizing) shows how natural the slot is.
- `reading_v2.jsonl` starts as a copy of the HW2 `reading.jsonl`, so the four HW2 conditions are reused, not re-run.
- `data/options_num.json` was drafted by Claude (table in `scripts/make_options_num.py`) and checked by the author (2026-11-30).

- The HW3 scripts, the two notebooks, and `scripts/make_hw3_tables.py` (which writes the LaTeX for Tables 2, 5, 8 and the new rows of Table 6 directly from the summary files) were written by Claude at the author's request; see Appendix B of the paper.

Kaggle (GPU T4 x2, Internet on): upload this folder as a dataset, then run `notebooks/hw3_writing.ipynb` and `notebooks/hw3_retrieval_reading.ipynb` with Save & Run All (Commit). In the HW3 runs, a single notebook cell ran the code cells of these notebooks in order.
