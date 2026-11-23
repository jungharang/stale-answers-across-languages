# Analysis III (reading): results

Stale rate = share of presentations in which the reader picked the OLD answer.

## Qwen/Qwen2.5-1.5B-Instruct

Comprehension filter: 45 of 49 items pass (38 of 41 numeric items).

Single-fact accuracy (picked the new answer), by (fact language - query language):

- EN-EN: 98.5%
- KO-KO: 95.4%
- KO-EN: 95.9%
- EN-KO: 95.4%

Stale rate by condition (all filtered items, all orders):

| old-new-query | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 41.9% | 37.2% |
| KO-KO-KO | 36.4% | 35.8% |
| EN-KO-EN | 67.2% | 63.6% |
| KO-EN-KO | 45.0% | 41.7% |

Contrast: mismatch minus same language (percentage points):

| subset | dates | items | mismatch | same | delta | 95% CI | p (perm.) | McNemar b/c, p |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric, filtered | pooled | 38 | 48.6 | 34.8 | +13.8 | [+9.7, +18.2] | 0.000 | 5/0, 0.062 |
| PRIMARY: numeric, filtered | no dates | 38 | 50.3 | 36.3 | +14.0 | [+9.7, +18.6] | 0.000 | 5/0, 0.062 |
| PRIMARY: numeric, filtered | dates shown | 38 | 46.9 | 33.2 | +13.7 | [+9.4, +17.9] | 0.000 | 7/0, 0.016 |
| numeric, filtered, w/o inferred | pooled | 36 | 50.6 | 36.5 | +14.1 | [+9.8, +18.2] | 0.000 | 5/0, 0.062 |
| numeric, filtered, w/o inferred | no dates | 36 | 52.4 | 38.2 | +14.2 | [+9.7, +18.9] | 0.000 | 5/0, 0.062 |
| numeric, filtered, w/o inferred | dates shown | 36 | 48.8 | 34.9 | +13.9 | [+9.5, +18.2] | 0.000 | 7/0, 0.016 |
| all, filtered | pooled | 45 | 54.4 | 37.8 | +16.5 | [+11.9, +21.6] | 0.000 | 9/0, 0.004 |
| all, filtered | no dates | 45 | 56.1 | 39.2 | +16.9 | [+11.9, +22.1] | 0.000 | 8/0, 0.008 |
| all, filtered | dates shown | 45 | 52.6 | 36.5 | +16.1 | [+11.7, +21.0] | 0.000 | 11/0, 0.001 |
| numeric, no filter | pooled | 41 | 50.2 | 36.6 | +13.6 | [+9.8, +17.8] | 0.000 | 7/0, 0.016 |
| numeric, no filter | no dates | 41 | 51.8 | 38.3 | +13.6 | [+9.6, +17.8] | 0.000 | 7/0, 0.016 |
| numeric, no filter | dates shown | 41 | 48.5 | 34.9 | +13.6 | [+9.6, +17.7] | 0.000 | 8/0, 0.008 |

## Qwen/Qwen2.5-3B-Instruct

Comprehension filter: 46 of 49 items pass (38 of 41 numeric items).

Single-fact accuracy (picked the new answer), by (fact language - query language):

- EN-EN: 98.5%
- KO-KO: 95.4%
- KO-EN: 95.9%
- EN-KO: 98.5%

Stale rate by condition (all filtered items, all orders):

| old-new-query | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 37.5% | 27.7% |
| KO-KO-KO | 35.1% | 29.9% |
| EN-KO-EN | 67.7% | 52.4% |
| KO-EN-KO | 46.7% | 41.0% |

Contrast: mismatch minus same language (percentage points):

| subset | dates | items | mismatch | same | delta | 95% CI | p (perm.) | McNemar b/c, p |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric, filtered | pooled | 38 | 46.5 | 29.9 | +16.6 | [+10.8, +22.0] | 0.000 | 11/0, 0.001 |
| PRIMARY: numeric, filtered | no dates | 38 | 51.6 | 33.7 | +17.9 | [+11.5, +24.0] | 0.000 | 13/0, 0.000 |
| PRIMARY: numeric, filtered | dates shown | 38 | 41.3 | 26.0 | +15.3 | [+9.4, +20.9] | 0.000 | 9/1, 0.021 |
| numeric, filtered, w/o inferred | pooled | 36 | 48.5 | 31.4 | +17.1 | [+11.0, +22.7] | 0.000 | 11/0, 0.001 |
| numeric, filtered, w/o inferred | no dates | 36 | 53.6 | 35.4 | +18.2 | [+11.6, +24.5] | 0.000 | 13/0, 0.000 |
| numeric, filtered, w/o inferred | dates shown | 36 | 43.4 | 27.4 | +16.0 | [+9.5, +21.5] | 0.000 | 9/1, 0.021 |
| all, filtered | pooled | 46 | 52.0 | 32.5 | +19.4 | [+13.6, +25.5] | 0.000 | 13/0, 0.000 |
| all, filtered | no dates | 46 | 57.2 | 36.3 | +20.9 | [+14.8, +27.6] | 0.000 | 16/0, 0.000 |
| all, filtered | dates shown | 46 | 46.7 | 28.8 | +17.9 | [+11.8, +23.6] | 0.000 | 10/1, 0.012 |
| numeric, no filter | pooled | 41 | 47.6 | 31.6 | +16.0 | [+10.7, +21.4] | 0.000 | 11/0, 0.001 |
| numeric, no filter | no dates | 41 | 52.7 | 36.0 | +16.8 | [+11.1, +22.9] | 0.000 | 13/0, 0.000 |
| numeric, no filter | dates shown | 41 | 42.4 | 27.1 | +15.2 | [+9.5, +20.4] | 0.000 | 10/1, 0.012 |

## Qwen/Qwen2.5-7B-Instruct

Comprehension filter: 48 of 49 items pass (40 of 41 numeric items).

Single-fact accuracy (picked the new answer), by (fact language - query language):

- EN-EN: 99.0%
- KO-KO: 98.5%
- KO-EN: 98.5%
- EN-KO: 98.5%

Stale rate by condition (all filtered items, all orders):

| old-new-query | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 31.2% | 23.4% |
| KO-KO-KO | 37.8% | 28.1% |
| EN-KO-EN | 60.2% | 39.3% |
| KO-EN-KO | 38.3% | 28.6% |

Contrast: mismatch minus same language (percentage points):

| subset | dates | items | mismatch | same | delta | 95% CI | p (perm.) | McNemar b/c, p |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric, filtered | pooled | 40 | 37.6 | 27.3 | +10.3 | [+6.1, +14.7] | 0.000 | 7/1, 0.070 |
| PRIMARY: numeric, filtered | no dates | 40 | 46.1 | 31.6 | +14.5 | [+8.8, +20.5] | 0.000 | 10/2, 0.039 |
| PRIMARY: numeric, filtered | dates shown | 40 | 29.1 | 23.0 | +6.1 | [+2.5, +10.0] | 0.005 | 3/1, 0.625 |
| numeric, filtered, w/o inferred | pooled | 38 | 39.6 | 28.5 | +11.1 | [+6.7, +15.8] | 0.000 | 7/1, 0.070 |
| numeric, filtered, w/o inferred | no dates | 38 | 48.5 | 33.1 | +15.5 | [+9.4, +21.7] | 0.000 | 10/2, 0.039 |
| numeric, filtered, w/o inferred | dates shown | 38 | 30.6 | 23.8 | +6.7 | [+3.0, +11.2] | 0.003 | 3/1, 0.625 |
| all, filtered | pooled | 48 | 41.6 | 30.1 | +11.5 | [+7.2, +15.9] | 0.000 | 9/1, 0.021 |
| all, filtered | no dates | 48 | 49.2 | 34.5 | +14.7 | [+9.1, +20.4] | 0.000 | 11/2, 0.022 |
| all, filtered | dates shown | 48 | 34.0 | 25.8 | +8.2 | [+4.3, +12.2] | 0.000 | 4/1, 0.375 |
| numeric, no filter | pooled | 41 | 39.1 | 29.0 | +10.1 | [+6.0, +14.6] | 0.000 | 7/1, 0.070 |
| numeric, no filter | no dates | 41 | 47.4 | 33.2 | +14.2 | [+8.5, +20.1] | 0.000 | 10/2, 0.039 |
| numeric, no filter | dates shown | 41 | 30.8 | 24.7 | +6.1 | [+2.4, +9.9] | 0.004 | 3/1, 0.625 |
