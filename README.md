# Stale Answers Across Languages (HW2 code and data)

Code, data, and results for the paper *Stale Answers Across Languages: Where Korean--English Mixing Breaks Knowledge Updates in LLM Memory* (CSE4057 HW2).
We test whether a language mismatch between an old fact, a new fact, and the question makes a memory pipeline return the old fact, separately at writing (Analysis I), retrieval (II), and reading (III).

## Quick start: reproduce the paper tables from the saved results (CPU, seconds)

```bash
pip install -r requirements.txt
python scripts/analyze_writing.py   results/writing.jsonl   results/writing_summary.md    # Tables 2, 3, 4
python scripts/analyze_writing_posthoc.py results/writing.jsonl results/writing_posthoc.md  # Appendix post hoc table
python scripts/analyze_retrieval.py results/retrieval.jsonl results/retrieval_summary.md  # Tables 2, 5
python scripts/analyze_reading.py   results/reading.jsonl   results/reading_summary.md    # Tables 2, 6; Figure 2
python scripts/fact_order.py        results/reading.jsonl   results/reading_fact_order.md # Table 7
python scripts/examples.py                                                                 # Table 8
```

| Paper | Script | Output |
|---|---|---|
| Table 2 (main results) | `analyze_writing.py`, `analyze_retrieval.py`, `analyze_reading.py` | `PRIMARY: numeric` rows of each summary |
| Table 3 (7B event probabilities) | `analyze_writing.py` | condition table, Qwen2.5-7B |
| Table 4 (writing) | `analyze_writing.py` | `results/writing_summary.md` |
| Table 5 (retrieval) | `analyze_retrieval.py` | `results/retrieval_summary.md` |
| Table 6, Figure 2 (reading) | `analyze_reading.py` | `results/reading_summary.md` |
| Table 7 (fact order) | `fact_order.py` | `results/reading_fact_order.md` |
| Table 8 (examples) | `examples.py` | printed |

Table numbers follow the submitted PDF; check them against the final version.

## Environment and seeds

- Experiments ran on Kaggle notebooks (GPU T4 x2, Kaggle Python image of 2026-11-03), fp16, SDPA attention. The 7B model is loaded in 4-bit (bitsandbytes nf4).
- Packages: see `requirements.txt` (the versions installed in that Kaggle image were not pinned).
- Seeds: generation and probes use greedy decoding with seed 0; the distractor pool uses seed 13; bootstrap (2,000 resamples) and permutation tests (10,000) use seed 0; examples use seed 0.
- Models: `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-3B-Instruct`, `Qwen/Qwen2.5-7B-Instruct` (4-bit), `BAAI/bge-m3`.
- To rerun the experiments, use the commands in the sections below (GPU needed for Analyses I and III).

## Data preparation

| Step | Command | Output |
|---|---|---|
| 1. Extract the 68 two-evidence knowledge-update items (download `longmemeval_oracle.json` from the LongMemEval Hugging Face page first) | `python scripts/extract_ku.py data/longmemeval_oracle data/ku68.jsonl` | `data/ku68.jsonl` |
| 2. Annotation sheet for old answers | `python scripts/make_sheet.py data/ku68.jsonl data/claude_suggestions.json HW2_old_answer_annotation.xlsx` | xlsx |
| 3. Fixed distractor pool (40 sessions, seed 13, half translated) | `python scripts/build_distractor_pool.py data/longmemeval_s_cleaned.json data/ku68.jsonl data/distractor_pool.json` | `data/distractor_pool.json` |
| 4. Count characters to translate (free, no API call) | `python scripts/translate_google.py count --items data/ku68.jsonl --pool data/distractor_pool.json --options data/options_en.json` | printed count |
| 5. Machine translation EN->KO (Google Translation v2 Basic) | `GOOGLE_API_KEY=... python scripts/translate_google.py run --items data/ku68.jsonl --pool data/distractor_pool.json --options data/options_en.json --out data/mt_ko.json` | `data/mt_ko.json`, `data/mt_cache.json` |
| 6. Review sheet for the translation | `python scripts/make_review_sheet.py data/ku68.jsonl data/mt_ko.json review_ko.xlsx --annotation data/HW2_old_answer_annotation.xlsx` | xlsx |
| 7. Apply the review | `python scripts/apply_review.py data/mt_ko.json data/review_ko_done.xlsx data/ko_final.json` | `data/ko_final.json` |

LongMemEval_S (cleaned) is available at
`https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/main/longmemeval_s_cleaned.json`.
Only its non-evidence sessions are used, as distractors.

Never commit the API key. In Colab, store it under Secrets as `GOOGLE_API_KEY`.

## Provenance
- `data/options_en.json`: four answer options per usable item (new, old, two distractors), written by Claude; distractors were checked not to appear in the evidence turns. `kind` is numeric, text, or yes_no.
- `data/claude_suggestions.json`: item types and suggested old answers proposed by Claude; every row is verified by the author in the annotation sheet.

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

Per model: 784 single-fact prompts + 3,136 main prompts (49 items x 4 language conditions x 2 date conditions x 2 fact orders x 4 option orders).

## Analysis I (writing)

Same GPU setup as Analysis III. Greedy decoding, seed 0.
The update prompt is copied verbatim from mem0ai 1.0.11 (`scripts/mem0_update_prompt.py`, Apache-2.0); 1.0.11 is the last Mem0 release whose `add()` uses the ADD/UPDATE/DELETE/NONE update step (2.x is ADD-only).

| Step | Command |
|---|---|
| Show one prompt | `python scripts/run_writing.py --model X --out /dev/null --show-prompt` |
| Event probabilities (fast) | `python scripts/run_writing.py --model Qwen/Qwen2.5-1.5B-Instruct --mode probe --out results/writing.jsonl` |
| Full generation | `python scripts/run_writing.py --model Qwen/Qwen2.5-1.5B-Instruct --mode gen --out results/writing.jsonl` |
| 7B | add `--load-4bit` |
| Summary tables | `python scripts/analyze_writing.py results/writing.jsonl results/writing_summary.md` |
| Post-hoc (not planned): lenient parse, system-level outcome, invalid causes | `python scripts/analyze_writing_posthoc.py results/writing.jsonl results/writing_posthoc.md` |

Memory = old evidence turn (id 0) + 2 fixed distractor user turns from the pool (one English, one Korean); new fact = new evidence turn.
Conditions (old memory - new fact): EN-EN, KO-KO, EN-KO, KO-EN, EN-RT. 245 prompts per model and mode.
Outcome: the old memory is kept unchanged (stale) vs. updated/deleted, applied as mem0 1.0.11 applies the JSON.

## Analysis II (retrieval)

Requires `sentence-transformers` (GPU optional; Kaggle T4 used). No sampling, so results are deterministic up to fp16 rounding.

| Step | Command |
|---|---|
| (optional) Round-trip arm: Korean new fact back to English | `GOOGLE_API_KEY=... python scripts/translate_back.py data/ko_final.json data/backtrans_en.json` |
| Retrieval ranks (bge-m3) | `python scripts/run_retrieval.py --out results/retrieval.jsonl` |
| Summary tables | `python scripts/analyze_retrieval.py results/retrieval.jsonl results/retrieval_summary.md` |

Haystack per item: 466 turns from a fixed pool of 40 LongMemEval_S sessions (20 English, 20 machine-translated into Korean; `data/distractor_pool.json`, seed 13) plus the item's old and new evidence turns = 468 units. The query is the question.
Conditions (old-new-query): EN-EN-EN, KO-KO-KO, EN-KO-EN, KO-EN-KO, and EN-RT-EN if `data/backtrans_en.json` exists (new fact translated EN->KO->EN).
Metrics: rank inversion (new fact ranked below old fact), Recall@5/10 of the new fact, sim(new) - sim(old).

## Data provenance
- `data/ko_final.json`: Google machine translation (`data/mt_ko.json`) with 67 corrections from the review sheet (`data/review_ko_done.xlsx`). Corrections were made by Claude after comparing every row with the English; the author (native Korean speaker) checked them.
- `data/HW2_old_answer_annotation.xlsx`: old answers suggested by Claude and checked by the author; 49 items marked Use = Y.

## Licenses and third-party material

- LongMemEval (Wu et al., ICLR 2025) is released under the MIT License. `data/ku68.jsonl`, `data/distractor_pool.json`, and the translations in `data/mt_ko.json`, `data/ko_final.json`, and `data/backtrans_en.json` contain or translate LongMemEval text. Its license notice is in `THIRD_PARTY_NOTICES.md`.
- `scripts/mem0_update_prompt.py` is copied without changes from mem0ai 1.0.11 (Apache License 2.0); see `THIRD_PARTY_NOTICES.md`.
