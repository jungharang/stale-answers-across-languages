# Analysis III (reading), HW3: question language and language-neutral options

Stale rate = share of presentations in which the reader picked the OLD answer. Conditions are old-new-question.

## Qwen/Qwen2.5-1.5B-Instruct | options: lang

Comprehension filter: 45 of 49 items pass (38 of 41 numeric).

Single-fact accuracy (new-fact language - question language): EN-EN 98.5%, KO-KO 95.4%, KO-EN 95.9%, EN-KO 95.4%

| old-new-question | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 41.9% | 37.2% |
| KO-KO-KO | 36.4% | 35.8% |
| EN-KO-EN | 67.2% | 63.6% |
| KO-EN-KO | 45.0% | 41.7% |
| EN-KO-KO | 37.8% | 32.8% |
| KO-EN-EN | 16.1% | 14.2% |

| subset | dates | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric, filtered | pooled | mismatch, query=old - same | 38 | 48.6 | 34.8 | +13.8 | [+9.7, +18.2] | 0.000 |
| PRIMARY: numeric, filtered | pooled | mismatch, query=new - same | 38 | 22.5 | 34.8 | -12.3 | [-17.6, -6.9] | 0.000 |
| PRIMARY: numeric, filtered | pooled | EN-KO-EN - EN-EN-EN | 38 | 61.5 | 35.7 | +25.8 | [+17.3, +35.4] | 0.000 |
| PRIMARY: numeric, filtered | pooled | KO-EN-KO - KO-KO-KO | 38 | 35.7 | 33.9 | +1.8 | [-3.5, +7.4] | 0.563 |
| PRIMARY: numeric, filtered | pooled | EN-KO-KO - KO-KO-KO | 38 | 32.4 | 33.9 | -1.5 | [-9.5, +6.4] | 0.747 |
| PRIMARY: numeric, filtered | pooled | KO-EN-EN - EN-EN-EN | 38 | 12.5 | 35.7 | -23.2 | [-31.4, -15.8] | 0.000 |
| PRIMARY: numeric, filtered | pooled | query=old - query=new | 38 | 48.6 | 22.5 | +26.2 | [+19.7, +32.4] | 0.000 |
| PRIMARY: numeric, filtered | no dates | mismatch, query=old - same | 38 | 50.3 | 36.3 | +14.0 | [+9.7, +18.6] | 0.000 |
| PRIMARY: numeric, filtered | no dates | mismatch, query=new - same | 38 | 24.2 | 36.3 | -12.2 | [-17.9, -6.6] | 0.000 |
| PRIMARY: numeric, filtered | dates shown | mismatch, query=old - same | 38 | 46.9 | 33.2 | +13.7 | [+9.4, +17.9] | 0.000 |
| PRIMARY: numeric, filtered | dates shown | mismatch, query=new - same | 38 | 20.7 | 33.2 | -12.5 | [-17.9, -7.1] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | mismatch, query=old - same | 37 | 49.8 | 35.7 | +14.1 | [+10.0, +18.2] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | mismatch, query=new - same | 37 | 23.1 | 35.7 | -12.7 | [-18.2, -7.6] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | EN-KO-EN - EN-EN-EN | 37 | 63.0 | 36.7 | +26.4 | [+17.6, +35.3] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | KO-EN-KO - KO-KO-KO | 37 | 36.7 | 34.8 | +1.9 | [-3.4, +7.6] | 0.562 |
| numeric with num options (same items as num mode), filtered | pooled | EN-KO-KO - KO-KO-KO | 37 | 33.3 | 34.8 | -1.5 | [-10.5, +6.6] | 0.759 |
| numeric with num options (same items as num mode), filtered | pooled | KO-EN-EN - EN-EN-EN | 37 | 12.8 | 36.7 | -23.8 | [-31.8, -16.2] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | query=old - query=new | 37 | 49.8 | 23.1 | +26.8 | [+20.5, +33.2] | 0.000 |
| numeric with num options (same items as num mode), filtered | no dates | mismatch, query=old - same | 37 | 51.5 | 37.3 | +14.2 | [+9.8, +18.6] | 0.000 |
| numeric with num options (same items as num mode), filtered | no dates | mismatch, query=new - same | 37 | 24.8 | 37.3 | -12.5 | [-18.1, -7.4] | 0.000 |
| numeric with num options (same items as num mode), filtered | dates shown | mismatch, query=old - same | 37 | 48.1 | 34.1 | +14.0 | [+9.6, +18.2] | 0.000 |
| numeric with num options (same items as num mode), filtered | dates shown | mismatch, query=new - same | 37 | 21.3 | 34.1 | -12.8 | [-18.6, -7.8] | 0.000 |
| all, filtered | pooled | mismatch, query=old - same | 45 | 54.4 | 37.8 | +16.5 | [+11.9, +21.6] | 0.000 |
| all, filtered | pooled | mismatch, query=new - same | 45 | 25.2 | 37.8 | -12.6 | [-17.4, -8.0] | 0.000 |
| all, filtered | pooled | EN-KO-EN - EN-EN-EN | 45 | 65.4 | 39.6 | +25.8 | [+18.5, +34.2] | 0.000 |
| all, filtered | pooled | KO-EN-KO - KO-KO-KO | 45 | 43.3 | 36.1 | +7.2 | [+0.4, +14.6] | 0.049 |
| all, filtered | pooled | EN-KO-KO - KO-KO-KO | 45 | 35.3 | 36.1 | -0.8 | [-7.8, +5.8] | 0.848 |
| all, filtered | pooled | KO-EN-EN - EN-EN-EN | 45 | 15.1 | 39.6 | -24.4 | [-31.8, -17.2] | 0.000 |
| all, filtered | pooled | query=old - query=new | 45 | 54.4 | 25.2 | +29.2 | [+22.8, +35.8] | 0.000 |
| all, filtered | no dates | mismatch, query=old - same | 45 | 56.1 | 39.2 | +16.9 | [+11.9, +22.1] | 0.000 |
| all, filtered | no dates | mismatch, query=new - same | 45 | 26.9 | 39.2 | -12.2 | [-17.2, -7.1] | 0.000 |
| all, filtered | dates shown | mismatch, query=old - same | 45 | 52.6 | 36.5 | +16.1 | [+11.7, +21.0] | 0.000 |
| all, filtered | dates shown | mismatch, query=new - same | 45 | 23.5 | 36.5 | -13.1 | [-18.2, -8.5] | 0.000 |

## Qwen/Qwen2.5-1.5B-Instruct | options: num

Comprehension filter: 36 of 39 items pass (36 of 39 numeric).

Single-fact accuracy (new-fact language - question language): EN-EN 96.8%, KO-KO 94.2%, KO-EN 94.9%, EN-KO 96.8%

| old-new-question | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 39.2% | 33.0% |
| KO-KO-KO | 35.4% | 32.6% |
| EN-KO-EN | 63.9% | 61.5% |
| KO-EN-KO | 36.5% | 33.3% |
| EN-KO-KO | 38.2% | 32.6% |
| KO-EN-EN | 15.6% | 13.2% |

| subset | dates | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| numeric (num options), filtered | pooled | mismatch, query=old - same | 36 | 48.8 | 35.1 | +13.7 | [+9.6, +17.8] | 0.000 |
| numeric (num options), filtered | pooled | mismatch, query=new - same | 36 | 24.9 | 35.1 | -10.2 | [-15.8, -4.9] | 0.000 |
| numeric (num options), filtered | pooled | EN-KO-EN - EN-EN-EN | 36 | 62.7 | 36.1 | +26.6 | [+18.2, +35.2] | 0.000 |
| numeric (num options), filtered | pooled | KO-EN-KO - KO-KO-KO | 36 | 34.9 | 34.0 | +0.9 | [-4.0, +6.4] | 0.804 |
| numeric (num options), filtered | pooled | EN-KO-KO - KO-KO-KO | 36 | 35.4 | 34.0 | +1.4 | [-7.6, +10.1] | 0.779 |
| numeric (num options), filtered | pooled | KO-EN-EN - EN-EN-EN | 36 | 14.4 | 36.1 | -21.7 | [-30.4, -14.1] | 0.000 |
| numeric (num options), filtered | pooled | query=old - query=new | 36 | 48.8 | 24.9 | +23.9 | [+17.7, +30.6] | 0.000 |
| numeric (num options), filtered | no dates | mismatch, query=old - same | 36 | 50.2 | 37.3 | +12.8 | [+8.3, +17.5] | 0.000 |
| numeric (num options), filtered | no dates | mismatch, query=new - same | 36 | 26.9 | 37.3 | -10.4 | [-16.1, -5.0] | 0.001 |
| numeric (num options), filtered | dates shown | mismatch, query=old - same | 36 | 47.4 | 32.8 | +14.6 | [+10.6, +18.8] | 0.000 |
| numeric (num options), filtered | dates shown | mismatch, query=new - same | 36 | 22.9 | 32.8 | -9.9 | [-15.8, -4.3] | 0.001 |
| numeric (num options), filtered, w/o inferred | pooled | mismatch, query=old - same | 34 | 51.1 | 36.9 | +14.2 | [+9.7, +18.3] | 0.000 |
| numeric (num options), filtered, w/o inferred | pooled | mismatch, query=new - same | 34 | 26.0 | 36.9 | -10.9 | [-16.6, -5.9] | 0.000 |
| numeric (num options), filtered, w/o inferred | pooled | EN-KO-EN - EN-EN-EN | 34 | 65.6 | 38.2 | +27.4 | [+18.9, +36.2] | 0.000 |
| numeric (num options), filtered, w/o inferred | pooled | KO-EN-KO - KO-KO-KO | 34 | 36.6 | 35.7 | +0.9 | [-4.2, +6.8] | 0.801 |
| numeric (num options), filtered, w/o inferred | pooled | EN-KO-KO - KO-KO-KO | 34 | 36.9 | 35.7 | +1.3 | [-8.5, +10.3] | 0.808 |
| numeric (num options), filtered, w/o inferred | pooled | KO-EN-EN - EN-EN-EN | 34 | 15.1 | 38.2 | -23.2 | [-31.8, -15.3] | 0.000 |
| numeric (num options), filtered, w/o inferred | pooled | query=old - query=new | 34 | 51.1 | 26.0 | +25.1 | [+19.1, +31.7] | 0.000 |
| numeric (num options), filtered, w/o inferred | no dates | mismatch, query=old - same | 34 | 52.6 | 39.3 | +13.2 | [+8.3, +17.8] | 0.000 |
| numeric (num options), filtered, w/o inferred | no dates | mismatch, query=new - same | 34 | 28.1 | 39.3 | -11.2 | [-16.9, -5.7] | 0.001 |
| numeric (num options), filtered, w/o inferred | dates shown | mismatch, query=old - same | 34 | 49.6 | 34.6 | +15.1 | [+10.8, +19.1] | 0.000 |
| numeric (num options), filtered, w/o inferred | dates shown | mismatch, query=new - same | 34 | 23.9 | 34.6 | -10.7 | [-16.7, -5.3] | 0.000 |

## Qwen/Qwen2.5-3B-Instruct | options: lang

Comprehension filter: 46 of 49 items pass (38 of 41 numeric).

Single-fact accuracy (new-fact language - question language): EN-EN 98.5%, KO-KO 95.4%, KO-EN 95.9%, EN-KO 98.5%

| old-new-question | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 37.5% | 27.7% |
| KO-KO-KO | 35.1% | 29.9% |
| EN-KO-EN | 67.7% | 52.4% |
| KO-EN-KO | 46.7% | 41.0% |
| EN-KO-KO | 31.5% | 27.7% |
| KO-EN-EN | 20.4% | 19.0% |

| subset | dates | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric, filtered | pooled | mismatch, query=old - same | 38 | 46.5 | 29.9 | +16.6 | [+10.8, +22.0] | 0.000 |
| PRIMARY: numeric, filtered | pooled | mismatch, query=new - same | 38 | 21.5 | 29.9 | -8.3 | [-15.4, -2.1] | 0.013 |
| PRIMARY: numeric, filtered | pooled | EN-KO-EN - EN-EN-EN | 38 | 54.4 | 30.9 | +23.5 | [+14.0, +33.2] | 0.000 |
| PRIMARY: numeric, filtered | pooled | KO-EN-KO - KO-KO-KO | 38 | 38.5 | 28.8 | +9.7 | [+0.5, +18.9] | 0.058 |
| PRIMARY: numeric, filtered | pooled | EN-KO-KO - KO-KO-KO | 38 | 24.2 | 28.8 | -4.6 | [-14.1, +4.3] | 0.354 |
| PRIMARY: numeric, filtered | pooled | KO-EN-EN - EN-EN-EN | 38 | 18.9 | 30.9 | -12.0 | [-20.2, -4.6] | 0.005 |
| PRIMARY: numeric, filtered | pooled | query=old - query=new | 38 | 46.5 | 21.5 | +24.9 | [+17.9, +32.3] | 0.000 |
| PRIMARY: numeric, filtered | no dates | mismatch, query=old - same | 38 | 51.6 | 33.7 | +17.9 | [+11.5, +24.0] | 0.000 |
| PRIMARY: numeric, filtered | no dates | mismatch, query=new - same | 38 | 22.9 | 33.7 | -10.9 | [-18.1, -4.4] | 0.001 |
| PRIMARY: numeric, filtered | dates shown | mismatch, query=old - same | 38 | 41.3 | 26.0 | +15.3 | [+9.4, +20.9] | 0.000 |
| PRIMARY: numeric, filtered | dates shown | mismatch, query=new - same | 38 | 20.2 | 26.0 | -5.8 | [-13.0, +0.8] | 0.118 |
| numeric with num options (same items as num mode), filtered | pooled | mismatch, query=old - same | 36 | 47.6 | 30.6 | +17.0 | [+11.0, +22.9] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | mismatch, query=new - same | 36 | 22.0 | 30.6 | -8.6 | [-15.5, -2.3] | 0.017 |
| numeric with num options (same items as num mode), filtered | pooled | EN-KO-EN - EN-EN-EN | 36 | 55.6 | 31.6 | +24.0 | [+14.4, +34.2] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | KO-EN-KO - KO-KO-KO | 36 | 39.6 | 29.5 | +10.1 | [+1.0, +19.8] | 0.063 |
| numeric with num options (same items as num mode), filtered | pooled | EN-KO-KO - KO-KO-KO | 36 | 24.1 | 29.5 | -5.4 | [-15.3, +3.8] | 0.301 |
| numeric with num options (same items as num mode), filtered | pooled | KO-EN-EN - EN-EN-EN | 36 | 19.8 | 31.6 | -11.8 | [-20.3, -3.8] | 0.010 |
| numeric with num options (same items as num mode), filtered | pooled | query=old - query=new | 36 | 47.6 | 22.0 | +25.6 | [+18.7, +33.2] | 0.000 |
| numeric with num options (same items as num mode), filtered | no dates | mismatch, query=old - same | 36 | 52.8 | 34.2 | +18.6 | [+12.3, +25.2] | 0.000 |
| numeric with num options (same items as num mode), filtered | no dates | mismatch, query=new - same | 36 | 23.3 | 34.2 | -10.9 | [-18.1, -4.5] | 0.002 |
| numeric with num options (same items as num mode), filtered | dates shown | mismatch, query=old - same | 36 | 42.4 | 26.9 | +15.5 | [+9.0, +21.2] | 0.000 |
| numeric with num options (same items as num mode), filtered | dates shown | mismatch, query=new - same | 36 | 20.7 | 26.9 | -6.2 | [-13.5, +0.3] | 0.106 |
| all, filtered | pooled | mismatch, query=old - same | 46 | 52.0 | 32.5 | +19.4 | [+13.6, +25.5] | 0.000 |
| all, filtered | pooled | mismatch, query=new - same | 46 | 24.7 | 32.5 | -7.9 | [-14.1, -2.2] | 0.012 |
| all, filtered | pooled | EN-KO-EN - EN-EN-EN | 46 | 60.1 | 32.6 | +27.4 | [+18.3, +37.4] | 0.000 |
| all, filtered | pooled | KO-EN-KO - KO-KO-KO | 46 | 43.9 | 32.5 | +11.4 | [+3.1, +19.6] | 0.009 |
| all, filtered | pooled | EN-KO-KO - KO-KO-KO | 46 | 29.6 | 32.5 | -2.9 | [-11.3, +5.4] | 0.530 |
| all, filtered | pooled | KO-EN-EN - EN-EN-EN | 46 | 19.7 | 32.6 | -12.9 | [-20.7, -5.6] | 0.001 |
| all, filtered | pooled | query=old - query=new | 46 | 52.0 | 24.7 | +27.3 | [+20.6, +34.5] | 0.000 |
| all, filtered | no dates | mismatch, query=old - same | 46 | 57.2 | 36.3 | +20.9 | [+14.8, +27.6] | 0.000 |
| all, filtered | no dates | mismatch, query=new - same | 46 | 26.0 | 36.3 | -10.3 | [-17.0, -4.2] | 0.002 |
| all, filtered | dates shown | mismatch, query=old - same | 46 | 46.7 | 28.8 | +17.9 | [+11.8, +23.6] | 0.000 |
| all, filtered | dates shown | mismatch, query=new - same | 46 | 23.4 | 28.8 | -5.4 | [-11.5, +0.3] | 0.098 |

## Qwen/Qwen2.5-3B-Instruct | options: num

Comprehension filter: 35 of 39 items pass (35 of 39 numeric).

Single-fact accuracy (new-fact language - question language): EN-EN 98.1%, KO-KO 92.3%, KO-EN 94.9%, EN-KO 97.4%

| old-new-question | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 36.1% | 26.8% |
| KO-KO-KO | 34.6% | 27.5% |
| EN-KO-EN | 61.8% | 48.2% |
| KO-EN-KO | 40.0% | 35.0% |
| EN-KO-KO | 29.6% | 26.8% |
| KO-EN-EN | 21.4% | 18.9% |

| subset | dates | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| numeric (num options), filtered | pooled | mismatch, query=old - same | 35 | 46.2 | 31.2 | +15.0 | [+9.8, +20.4] | 0.000 |
| numeric (num options), filtered | pooled | mismatch, query=new - same | 35 | 24.2 | 31.2 | -7.1 | [-14.6, -0.7] | 0.055 |
| numeric (num options), filtered | pooled | EN-KO-EN - EN-EN-EN | 35 | 55.0 | 31.4 | +23.6 | [+13.9, +33.8] | 0.000 |
| numeric (num options), filtered | pooled | KO-EN-KO - KO-KO-KO | 35 | 37.5 | 31.1 | +6.4 | [-1.8, +14.6] | 0.157 |
| numeric (num options), filtered | pooled | EN-KO-KO - KO-KO-KO | 35 | 28.2 | 31.1 | -2.9 | [-12.1, +5.5] | 0.559 |
| numeric (num options), filtered | pooled | KO-EN-EN - EN-EN-EN | 35 | 20.2 | 31.4 | -11.2 | [-21.2, -2.5] | 0.019 |
| numeric (num options), filtered | pooled | query=old - query=new | 35 | 46.2 | 24.2 | +22.1 | [+14.8, +30.5] | 0.000 |
| numeric (num options), filtered | no dates | mismatch, query=old - same | 35 | 50.9 | 35.4 | +15.5 | [+9.6, +21.4] | 0.000 |
| numeric (num options), filtered | no dates | mismatch, query=new - same | 35 | 25.5 | 35.4 | -9.8 | [-17.7, -3.2] | 0.007 |
| numeric (num options), filtered | dates shown | mismatch, query=old - same | 35 | 41.6 | 27.1 | +14.5 | [+8.9, +20.0] | 0.000 |
| numeric (num options), filtered | dates shown | mismatch, query=new - same | 35 | 22.9 | 27.1 | -4.3 | [-12.0, +2.9] | 0.294 |
| numeric (num options), filtered, w/o inferred | pooled | mismatch, query=old - same | 33 | 48.6 | 33.0 | +15.5 | [+10.1, +20.8] | 0.000 |
| numeric (num options), filtered, w/o inferred | pooled | mismatch, query=new - same | 33 | 25.6 | 33.0 | -7.5 | [-15.3, -0.6] | 0.055 |
| numeric (num options), filtered, w/o inferred | pooled | EN-KO-EN - EN-EN-EN | 33 | 57.8 | 33.1 | +24.6 | [+14.4, +34.8] | 0.000 |
| numeric (num options), filtered, w/o inferred | pooled | KO-EN-KO - KO-KO-KO | 33 | 39.4 | 33.0 | +6.4 | [-1.9, +15.3] | 0.179 |
| numeric (num options), filtered, w/o inferred | pooled | EN-KO-KO - KO-KO-KO | 33 | 29.9 | 33.0 | -3.0 | [-12.5, +6.1] | 0.567 |
| numeric (num options), filtered, w/o inferred | pooled | KO-EN-EN - EN-EN-EN | 33 | 21.2 | 33.1 | -11.9 | [-22.2, -2.7] | 0.023 |
| numeric (num options), filtered, w/o inferred | pooled | query=old - query=new | 33 | 48.6 | 25.6 | +23.0 | [+15.6, +31.5] | 0.000 |
| numeric (num options), filtered, w/o inferred | no dates | mismatch, query=old - same | 33 | 53.2 | 37.3 | +15.9 | [+10.0, +22.0] | 0.000 |
| numeric (num options), filtered, w/o inferred | no dates | mismatch, query=new - same | 33 | 26.9 | 37.3 | -10.4 | [-18.4, -3.2] | 0.008 |
| numeric (num options), filtered, w/o inferred | dates shown | mismatch, query=old - same | 33 | 43.9 | 28.8 | +15.2 | [+9.3, +20.6] | 0.000 |
| numeric (num options), filtered, w/o inferred | dates shown | mismatch, query=new - same | 33 | 24.2 | 28.8 | -4.5 | [-12.5, +3.0] | 0.299 |

## Qwen/Qwen2.5-7B-Instruct | options: lang

Comprehension filter: 48 of 49 items pass (40 of 41 numeric).

Single-fact accuracy (new-fact language - question language): EN-EN 99.0%, KO-KO 98.5%, KO-EN 98.5%, EN-KO 98.5%

| old-new-question | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 31.2% | 23.4% |
| KO-KO-KO | 37.8% | 28.1% |
| EN-KO-EN | 60.2% | 39.3% |
| KO-EN-KO | 38.3% | 28.6% |
| EN-KO-KO | 34.4% | 25.0% |
| KO-EN-EN | 22.4% | 17.2% |

| subset | dates | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric, filtered | pooled | mismatch, query=old - same | 40 | 37.6 | 27.3 | +10.3 | [+6.1, +14.7] | 0.000 |
| PRIMARY: numeric, filtered | pooled | mismatch, query=new - same | 40 | 20.1 | 27.3 | -7.2 | [-11.5, -2.9] | 0.003 |
| PRIMARY: numeric, filtered | pooled | EN-KO-EN - EN-EN-EN | 40 | 44.8 | 24.2 | +20.6 | [+12.3, +29.1] | 0.000 |
| PRIMARY: numeric, filtered | pooled | KO-EN-KO - KO-KO-KO | 40 | 30.3 | 30.3 | +0.0 | [-7.3, +6.2] | 1.000 |
| PRIMARY: numeric, filtered | pooled | EN-KO-KO - KO-KO-KO | 40 | 25.2 | 30.3 | -5.2 | [-12.0, +1.7] | 0.154 |
| PRIMARY: numeric, filtered | pooled | KO-EN-EN - EN-EN-EN | 40 | 15.0 | 24.2 | -9.2 | [-14.7, -3.9] | 0.002 |
| PRIMARY: numeric, filtered | pooled | query=old - query=new | 40 | 37.6 | 20.1 | +17.5 | [+12.3, +22.7] | 0.000 |
| PRIMARY: numeric, filtered | no dates | mismatch, query=old - same | 40 | 46.1 | 31.6 | +14.5 | [+8.8, +20.5] | 0.000 |
| PRIMARY: numeric, filtered | no dates | mismatch, query=new - same | 40 | 23.8 | 31.6 | -7.8 | [-13.8, -1.9] | 0.017 |
| PRIMARY: numeric, filtered | dates shown | mismatch, query=old - same | 40 | 29.1 | 23.0 | +6.1 | [+2.5, +10.0] | 0.005 |
| PRIMARY: numeric, filtered | dates shown | mismatch, query=new - same | 40 | 16.4 | 23.0 | -6.6 | [-10.3, -3.0] | 0.002 |
| numeric with num options (same items as num mode), filtered | pooled | mismatch, query=old - same | 38 | 37.4 | 26.9 | +10.5 | [+6.1, +14.9] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | mismatch, query=new - same | 38 | 20.1 | 26.9 | -6.8 | [-11.5, -2.1] | 0.006 |
| numeric with num options (same items as num mode), filtered | pooled | EN-KO-EN - EN-EN-EN | 38 | 44.4 | 23.4 | +21.1 | [+12.0, +29.8] | 0.000 |
| numeric with num options (same items as num mode), filtered | pooled | KO-EN-KO - KO-KO-KO | 38 | 30.4 | 30.4 | +0.0 | [-7.4, +7.1] | 1.000 |
| numeric with num options (same items as num mode), filtered | pooled | EN-KO-KO - KO-KO-KO | 38 | 25.0 | 30.4 | -5.4 | [-12.5, +1.5] | 0.146 |
| numeric with num options (same items as num mode), filtered | pooled | KO-EN-EN - EN-EN-EN | 38 | 15.1 | 23.4 | -8.2 | [-13.7, -3.3] | 0.005 |
| numeric with num options (same items as num mode), filtered | pooled | query=old - query=new | 38 | 37.4 | 20.1 | +17.4 | [+11.8, +23.1] | 0.000 |
| numeric with num options (same items as num mode), filtered | no dates | mismatch, query=old - same | 38 | 46.2 | 31.1 | +15.1 | [+9.2, +21.1] | 0.000 |
| numeric with num options (same items as num mode), filtered | no dates | mismatch, query=new - same | 38 | 23.8 | 31.1 | -7.2 | [-13.3, -0.8] | 0.030 |
| numeric with num options (same items as num mode), filtered | dates shown | mismatch, query=old - same | 38 | 28.6 | 22.7 | +5.9 | [+2.0, +10.0] | 0.010 |
| numeric with num options (same items as num mode), filtered | dates shown | mismatch, query=new - same | 38 | 16.3 | 22.7 | -6.4 | [-10.2, -2.5] | 0.003 |
| all, filtered | pooled | mismatch, query=old - same | 48 | 41.6 | 30.1 | +11.5 | [+7.2, +15.9] | 0.000 |
| all, filtered | pooled | mismatch, query=new - same | 48 | 24.7 | 30.1 | -5.4 | [-9.4, -1.4] | 0.013 |
| all, filtered | pooled | EN-KO-EN - EN-EN-EN | 48 | 49.7 | 27.3 | +22.4 | [+14.2, +30.7] | 0.000 |
| all, filtered | pooled | KO-EN-KO - KO-KO-KO | 48 | 33.5 | 32.9 | +0.5 | [-6.0, +7.2] | 0.905 |
| all, filtered | pooled | EN-KO-KO - KO-KO-KO | 48 | 29.7 | 32.9 | -3.3 | [-9.2, +2.9] | 0.333 |
| all, filtered | pooled | KO-EN-EN - EN-EN-EN | 48 | 19.8 | 27.3 | -7.6 | [-12.2, -2.7] | 0.005 |
| all, filtered | pooled | query=old - query=new | 48 | 41.6 | 24.7 | +16.9 | [+11.9, +22.1] | 0.000 |
| all, filtered | no dates | mismatch, query=old - same | 48 | 49.2 | 34.5 | +14.7 | [+9.1, +20.4] | 0.000 |
| all, filtered | no dates | mismatch, query=new - same | 48 | 28.4 | 34.5 | -6.1 | [-11.3, -0.9] | 0.031 |
| all, filtered | dates shown | mismatch, query=old - same | 48 | 34.0 | 25.8 | +8.2 | [+4.3, +12.2] | 0.000 |
| all, filtered | dates shown | mismatch, query=new - same | 48 | 21.1 | 25.8 | -4.7 | [-8.3, -1.0] | 0.018 |

## Qwen/Qwen2.5-7B-Instruct | options: num

Comprehension filter: 37 of 39 items pass (37 of 39 numeric).

Single-fact accuracy (new-fact language - question language): EN-EN 97.4%, KO-KO 96.8%, KO-EN 96.8%, EN-KO 96.8%

| old-new-question | no dates | dates shown |
|---|---|---|
| EN-EN-EN | 26.7% | 17.9% |
| KO-KO-KO | 36.8% | 28.0% |
| EN-KO-EN | 55.1% | 32.4% |
| KO-EN-KO | 36.8% | 25.7% |
| EN-KO-KO | 31.8% | 20.9% |
| KO-EN-EN | 19.3% | 14.2% |

| subset | dates | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| numeric (num options), filtered | pooled | mismatch, query=old - same | 37 | 37.5 | 27.4 | +10.1 | [+5.7, +14.8] | 0.000 |
| numeric (num options), filtered | pooled | mismatch, query=new - same | 37 | 21.5 | 27.4 | -5.8 | [-10.1, -1.7] | 0.015 |
| numeric (num options), filtered | pooled | EN-KO-EN - EN-EN-EN | 37 | 43.8 | 22.3 | +21.5 | [+12.7, +30.4] | 0.000 |
| numeric (num options), filtered | pooled | KO-EN-KO - KO-KO-KO | 37 | 31.2 | 32.4 | -1.2 | [-8.8, +6.1] | 0.798 |
| numeric (num options), filtered | pooled | EN-KO-KO - KO-KO-KO | 37 | 26.4 | 32.4 | -6.1 | [-12.8, +0.7] | 0.092 |
| numeric (num options), filtered | pooled | KO-EN-EN - EN-EN-EN | 37 | 16.7 | 22.3 | -5.6 | [-10.3, -1.2] | 0.032 |
| numeric (num options), filtered | pooled | query=old - query=new | 37 | 37.5 | 21.5 | +16.0 | [+10.5, +21.9] | 0.000 |
| numeric (num options), filtered | no dates | mismatch, query=old - same | 37 | 45.9 | 31.8 | +14.2 | [+7.6, +21.1] | 0.000 |
| numeric (num options), filtered | no dates | mismatch, query=new - same | 37 | 25.5 | 31.8 | -6.2 | [-12.0, -0.5] | 0.057 |
| numeric (num options), filtered | dates shown | mismatch, query=old - same | 37 | 29.1 | 23.0 | +6.1 | [+2.2, +10.3] | 0.006 |
| numeric (num options), filtered | dates shown | mismatch, query=new - same | 37 | 17.6 | 23.0 | -5.4 | [-8.8, -2.2] | 0.004 |
| numeric (num options), filtered, w/o inferred | pooled | mismatch, query=old - same | 35 | 39.6 | 28.7 | +11.0 | [+5.9, +15.9] | 0.000 |
| numeric (num options), filtered, w/o inferred | pooled | mismatch, query=new - same | 35 | 22.8 | 28.7 | -5.9 | [-10.4, -1.4] | 0.019 |
| numeric (num options), filtered, w/o inferred | pooled | EN-KO-EN - EN-EN-EN | 35 | 46.2 | 23.0 | +23.2 | [+14.3, +31.8] | 0.000 |
| numeric (num options), filtered, w/o inferred | pooled | KO-EN-KO - KO-KO-KO | 35 | 33.0 | 34.3 | -1.2 | [-9.6, +6.4] | 0.812 |
| numeric (num options), filtered, w/o inferred | pooled | EN-KO-KO - KO-KO-KO | 35 | 27.9 | 34.3 | -6.4 | [-13.8, +0.5] | 0.094 |
| numeric (num options), filtered, w/o inferred | pooled | KO-EN-EN - EN-EN-EN | 35 | 17.7 | 23.0 | -5.4 | [-10.4, -0.7] | 0.051 |
| numeric (num options), filtered, w/o inferred | pooled | query=old - query=new | 35 | 39.6 | 22.8 | +16.9 | [+10.9, +22.9] | 0.000 |
| numeric (num options), filtered, w/o inferred | no dates | mismatch, query=old - same | 35 | 48.6 | 33.4 | +15.2 | [+8.0, +22.9] | 0.000 |
| numeric (num options), filtered, w/o inferred | no dates | mismatch, query=new - same | 35 | 27.0 | 33.4 | -6.4 | [-12.7, +0.0] | 0.066 |
| numeric (num options), filtered, w/o inferred | dates shown | mismatch, query=old - same | 35 | 30.7 | 23.9 | +6.8 | [+2.7, +10.9] | 0.003 |
| numeric (num options), filtered, w/o inferred | dates shown | mismatch, query=new - same | 35 | 18.6 | 23.9 | -5.4 | [-9.1, -2.0] | 0.006 |

