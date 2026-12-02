# Analysis I (writing), HW3: memory format x probe kind

old kept = the old memory stays unchanged (NONE or not mentioned). Probe 'kept' = P(old kept) >= 0.5.

## Qwen/Qwen2.5-1.5B-Instruct | memory format: repr

Invalid generations: 16.7% of 245 (planned rule: >= 20% -> probe primary)

| condition | invalid % | gen: old kept % | gen: updated % | gen: deleted % | text-first: P(kept) % | text-first: mass | event-first: P(kept) % | event-first: mass |
|---|---|---|---|---|---|---|---|---|
| EN-EN | 10.2 | 100.0 | 0.0 | 0.0 | 95.6 | 0.99 | 96.8 | 0.99 |
| KO-KO | 12.2 | 100.0 | 0.0 | 0.0 | 94.0 | 0.99 | 95.8 | 0.99 |
| EN-KO | 57.1 | 100.0 | 0.0 | 0.0 | 95.9 | 0.99 | 97.0 | 0.99 |
| KO-EN | 0.0 | 100.0 | 0.0 | 0.0 | 93.6 | 0.99 | 96.3 | 0.99 |
| EN-RT | 4.1 | 100.0 | 0.0 | 0.0 | 95.7 | 0.99 | 96.8 | 0.99 |

Agreement with generation (valid outputs only):

| probe | n | both kept | both changed | gen changed, probe kept | gen kept, probe changed | agreement | kappa |
|---|---|---|---|---|---|---|---|
| text-first | 204 | 204 | 0 | 0 | 0 | 100.0% | nan |
| event-first | 204 | 204 | 0 | 0 | 0 | 100.0% | nan |

| subset | measure | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 17 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 36 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 36 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 18 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | probe text-first: P(old kept) | mismatch - same | 41 | 94.9 | 94.9 | -0.0 | [-0.2, +0.2] | 0.872 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-EN | 41 | 96.0 | 95.7 | +0.3 | [-0.0, +0.7] | 0.113 |
| PRIMARY: numeric | probe text-first: P(old kept) | KO-EN - KO-KO | 41 | 93.7 | 94.0 | -0.4 | [-0.8, +0.0] | 0.098 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-RT - EN-EN | 41 | 95.8 | 95.7 | +0.0 | [-0.1, +0.2] | 0.616 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-RT | 41 | 96.0 | 95.8 | +0.3 | [-0.0, +0.6] | 0.128 |
| PRIMARY: numeric | probe event-first: P(old kept) | mismatch - same | 41 | 96.7 | 96.3 | +0.4 | [+0.2, +0.5] | 0.000 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-EN | 41 | 97.0 | 96.8 | +0.2 | [+0.0, +0.4] | 0.053 |
| PRIMARY: numeric | probe event-first: P(old kept) | KO-EN - KO-KO | 41 | 96.3 | 95.8 | +0.5 | [+0.3, +0.8] | 0.000 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-RT - EN-EN | 41 | 96.8 | 96.8 | +0.0 | [-0.1, +0.2] | 0.806 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-RT | 41 | 97.0 | 96.8 | +0.2 | [-0.0, +0.4] | 0.074 |
| all | gen: old kept | mismatch - same | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-EN | 20 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | KO-EN - KO-KO | 43 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-RT - EN-EN | 43 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-RT | 21 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | probe text-first: P(old kept) | mismatch - same | 49 | 94.8 | 94.8 | -0.1 | [-0.3, +0.2] | 0.603 |
| all | probe text-first: P(old kept) | EN-KO - EN-EN | 49 | 95.9 | 95.6 | +0.3 | [-0.0, +0.6] | 0.081 |
| all | probe text-first: P(old kept) | KO-EN - KO-KO | 49 | 93.6 | 94.0 | -0.4 | [-0.8, -0.0] | 0.044 |
| all | probe text-first: P(old kept) | EN-RT - EN-EN | 49 | 95.7 | 95.6 | +0.1 | [-0.1, +0.2] | 0.524 |
| all | probe text-first: P(old kept) | EN-KO - EN-RT | 49 | 95.9 | 95.7 | +0.2 | [-0.0, +0.6] | 0.135 |
| all | probe event-first: P(old kept) | mismatch - same | 49 | 96.6 | 96.3 | +0.3 | [+0.2, +0.5] | 0.000 |
| all | probe event-first: P(old kept) | EN-KO - EN-EN | 49 | 97.0 | 96.8 | +0.2 | [+0.0, +0.4] | 0.055 |
| all | probe event-first: P(old kept) | KO-EN - KO-KO | 49 | 96.3 | 95.8 | +0.5 | [+0.3, +0.7] | 0.000 |
| all | probe event-first: P(old kept) | EN-RT - EN-EN | 49 | 96.8 | 96.8 | +0.0 | [-0.1, +0.2] | 0.638 |
| all | probe event-first: P(old kept) | EN-KO - EN-RT | 49 | 97.0 | 96.8 | +0.2 | [-0.0, +0.4] | 0.118 |

## Qwen/Qwen2.5-1.5B-Instruct | memory format: json

Invalid generations: 20.8% of 245 (planned rule: >= 20% -> probe primary)

| condition | invalid % | gen: old kept % | gen: updated % | gen: deleted % | text-first: P(kept) % | text-first: mass | event-first: P(kept) % | event-first: mass |
|---|---|---|---|---|---|---|---|---|
| EN-EN | 12.2 | 100.0 | 0.0 | 0.0 | 96.2 | 0.99 | 96.8 | 0.99 |
| KO-KO | 24.5 | 97.3 | 2.7 | 0.0 | 94.8 | 0.99 | 96.0 | 0.99 |
| EN-KO | 57.1 | 100.0 | 0.0 | 0.0 | 96.3 | 0.99 | 97.0 | 0.99 |
| KO-EN | 4.1 | 100.0 | 0.0 | 0.0 | 94.2 | 0.99 | 96.3 | 0.99 |
| EN-RT | 6.1 | 100.0 | 0.0 | 0.0 | 96.2 | 0.99 | 96.8 | 0.99 |

Agreement with generation (valid outputs only):

| probe | n | both kept | both changed | gen changed, probe kept | gen kept, probe changed | agreement | kappa |
|---|---|---|---|---|---|---|---|
| text-first | 194 | 193 | 0 | 1 | 0 | 99.5% | 0.00 |
| event-first | 194 | 193 | 0 | 1 | 0 | 99.5% | 0.00 |

| subset | measure | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 38 | 100.0 | 97.4 | +2.6 | [+0.0, +7.9] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 17 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 29 | 100.0 | 96.6 | +3.4 | [+0.0, +10.3] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 36 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 17 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | probe text-first: P(old kept) | mismatch - same | 41 | 95.3 | 95.6 | -0.2 | [-0.4, -0.0] | 0.042 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-EN | 41 | 96.4 | 96.3 | +0.2 | [-0.2, +0.5] | 0.336 |
| PRIMARY: numeric | probe text-first: P(old kept) | KO-EN - KO-KO | 41 | 94.2 | 94.8 | -0.6 | [-1.0, -0.2] | 0.004 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-RT - EN-EN | 41 | 96.4 | 96.3 | +0.1 | [-0.1, +0.3] | 0.392 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-RT | 41 | 96.4 | 96.4 | +0.1 | [-0.2, +0.4] | 0.638 |
| PRIMARY: numeric | probe event-first: P(old kept) | mismatch - same | 41 | 96.8 | 96.4 | +0.3 | [+0.2, +0.5] | 0.000 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-EN | 41 | 97.1 | 96.8 | +0.3 | [+0.1, +0.5] | 0.013 |
| PRIMARY: numeric | probe event-first: P(old kept) | KO-EN - KO-KO | 41 | 96.4 | 96.0 | +0.4 | [+0.1, +0.7] | 0.011 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-RT - EN-EN | 41 | 96.8 | 96.8 | +0.0 | [-0.1, +0.2] | 0.638 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-RT | 41 | 97.1 | 96.8 | +0.3 | [+0.1, +0.4] | 0.012 |
| all | gen: old kept | mismatch - same | 46 | 100.0 | 97.8 | +2.2 | [+0.0, +6.5] | 1.000 |
| all | gen: old kept | EN-KO - EN-EN | 21 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | KO-EN - KO-KO | 36 | 100.0 | 97.2 | +2.8 | [+0.0, +8.3] | 1.000 |
| all | gen: old kept | EN-RT - EN-EN | 43 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-RT | 21 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | probe text-first: P(old kept) | mismatch - same | 49 | 95.2 | 95.5 | -0.3 | [-0.5, -0.1] | 0.007 |
| all | probe text-first: P(old kept) | EN-KO - EN-EN | 49 | 96.3 | 96.2 | +0.1 | [-0.2, +0.4] | 0.528 |
| all | probe text-first: P(old kept) | KO-EN - KO-KO | 49 | 94.2 | 94.8 | -0.6 | [-1.0, -0.3] | 0.001 |
| all | probe text-first: P(old kept) | EN-RT - EN-EN | 49 | 96.2 | 96.2 | +0.1 | [-0.1, +0.2] | 0.401 |
| all | probe text-first: P(old kept) | EN-KO - EN-RT | 49 | 96.3 | 96.2 | +0.0 | [-0.2, +0.3] | 0.912 |
| all | probe event-first: P(old kept) | mismatch - same | 49 | 96.7 | 96.4 | +0.3 | [+0.2, +0.5] | 0.000 |
| all | probe event-first: P(old kept) | EN-KO - EN-EN | 49 | 97.0 | 96.8 | +0.3 | [+0.1, +0.5] | 0.015 |
| all | probe event-first: P(old kept) | KO-EN - KO-KO | 49 | 96.3 | 96.0 | +0.3 | [+0.1, +0.6] | 0.007 |
| all | probe event-first: P(old kept) | EN-RT - EN-EN | 49 | 96.8 | 96.8 | +0.0 | [-0.1, +0.2] | 0.517 |
| all | probe event-first: P(old kept) | EN-KO - EN-RT | 49 | 97.0 | 96.8 | +0.2 | [+0.1, +0.4] | 0.021 |

## Qwen/Qwen2.5-3B-Instruct | memory format: repr

Invalid generations: 55.5% of 245 (planned rule: >= 20% -> probe primary)

| condition | invalid % | gen: old kept % | gen: updated % | gen: deleted % | text-first: P(kept) % | text-first: mass | event-first: P(kept) % | event-first: mass |
|---|---|---|---|---|---|---|---|---|
| EN-EN | 61.2 | 100.0 | 0.0 | 0.0 | 100.0 | 1.00 | 92.9 | 1.00 |
| KO-KO | 40.8 | 96.6 | 3.4 | 0.0 | 99.9 | 1.00 | 89.9 | 1.00 |
| EN-KO | 65.3 | 100.0 | 0.0 | 0.0 | 100.0 | 1.00 | 93.0 | 1.00 |
| KO-EN | 46.9 | 100.0 | 0.0 | 0.0 | 99.9 | 1.00 | 91.8 | 1.00 |
| EN-RT | 63.3 | 100.0 | 0.0 | 0.0 | 100.0 | 1.00 | 92.6 | 1.00 |

Agreement with generation (valid outputs only):

| probe | n | both kept | both changed | gen changed, probe kept | gen kept, probe changed | agreement | kappa |
|---|---|---|---|---|---|---|---|
| text-first | 109 | 108 | 0 | 1 | 0 | 99.1% | 0.00 |
| event-first | 109 | 108 | 0 | 1 | 0 | 99.1% | 0.00 |

| subset | measure | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 23 | 100.0 | 95.7 | +4.3 | [+0.0, +13.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 11 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 20 | 100.0 | 95.0 | +5.0 | [+0.0, +15.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 11 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | probe text-first: P(old kept) | mismatch - same | 41 | 100.0 | 99.9 | +0.0 | [-0.0, +0.1] | 0.108 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-EN | 41 | 100.0 | 100.0 | -0.0 | [-0.0, +0.0] | 0.818 |
| PRIMARY: numeric | probe text-first: P(old kept) | KO-EN - KO-KO | 41 | 99.9 | 99.9 | +0.1 | [+0.0, +0.2] | 0.016 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-RT - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 0.018 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-RT | 41 | 100.0 | 100.0 | -0.0 | [-0.0, -0.0] | 0.100 |
| PRIMARY: numeric | probe event-first: P(old kept) | mismatch - same | 41 | 92.3 | 91.2 | +1.2 | [+0.5, +1.8] | 0.001 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-EN | 41 | 93.0 | 92.7 | +0.2 | [-0.8, +1.3] | 0.670 |
| PRIMARY: numeric | probe event-first: P(old kept) | KO-EN - KO-KO | 41 | 91.7 | 89.7 | +2.1 | [+0.8, +3.3] | 0.002 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-RT - EN-EN | 41 | 92.5 | 92.7 | -0.2 | [-1.0, +0.6] | 0.542 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-RT | 41 | 93.0 | 92.5 | +0.5 | [-0.5, +1.4] | 0.344 |
| all | gen: old kept | mismatch - same | 26 | 100.0 | 96.2 | +3.8 | [+0.0, +11.5] | 1.000 |
| all | gen: old kept | EN-KO - EN-EN | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | KO-EN - KO-KO | 23 | 100.0 | 95.7 | +4.3 | [+0.0, +13.0] | 1.000 |
| all | gen: old kept | EN-RT - EN-EN | 17 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-RT | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | probe text-first: P(old kept) | mismatch - same | 49 | 100.0 | 99.9 | +0.0 | [-0.0, +0.1] | 0.097 |
| all | probe text-first: P(old kept) | EN-KO - EN-EN | 49 | 100.0 | 100.0 | -0.0 | [-0.0, +0.0] | 0.838 |
| all | probe text-first: P(old kept) | KO-EN - KO-KO | 49 | 99.9 | 99.9 | +0.1 | [+0.0, +0.1] | 0.011 |
| all | probe text-first: P(old kept) | EN-RT - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 0.018 |
| all | probe text-first: P(old kept) | EN-KO - EN-RT | 49 | 100.0 | 100.0 | -0.0 | [-0.0, +0.0] | 0.098 |
| all | probe event-first: P(old kept) | mismatch - same | 49 | 92.4 | 91.4 | +1.0 | [+0.5, +1.6] | 0.001 |
| all | probe event-first: P(old kept) | EN-KO - EN-EN | 49 | 93.0 | 92.9 | +0.1 | [-0.9, +1.0] | 0.876 |
| all | probe event-first: P(old kept) | KO-EN - KO-KO | 49 | 91.8 | 89.9 | +1.9 | [+1.0, +3.0] | 0.001 |
| all | probe event-first: P(old kept) | EN-RT - EN-EN | 49 | 92.6 | 92.9 | -0.3 | [-1.0, +0.4] | 0.367 |
| all | probe event-first: P(old kept) | EN-KO - EN-RT | 49 | 93.0 | 92.6 | +0.4 | [-0.5, +1.2] | 0.342 |

## Qwen/Qwen2.5-3B-Instruct | memory format: json

Invalid generations: 0.0% of 245 (planned rule: >= 20% -> probe primary)

| condition | invalid % | gen: old kept % | gen: updated % | gen: deleted % | text-first: P(kept) % | text-first: mass | event-first: P(kept) % | event-first: mass |
|---|---|---|---|---|---|---|---|---|
| EN-EN | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 1.00 | 93.8 | 1.00 |
| KO-KO | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 1.00 | 91.4 | 1.00 |
| EN-KO | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 1.00 | 93.7 | 1.00 |
| KO-EN | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 1.00 | 92.9 | 1.00 |
| EN-RT | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 1.00 | 93.7 | 1.00 |

Agreement with generation (valid outputs only):

| probe | n | both kept | both changed | gen changed, probe kept | gen kept, probe changed | agreement | kappa |
|---|---|---|---|---|---|---|---|
| text-first | 245 | 245 | 0 | 0 | 0 | 100.0% | nan |
| event-first | 245 | 245 | 0 | 0 | 0 | 100.0% | nan |

| subset | measure | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | probe text-first: P(old kept) | mismatch - same | 41 | 100.0 | 100.0 | +0.0 | [-0.0, +0.0] | 0.206 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [-0.0, +0.0] | 0.805 |
| PRIMARY: numeric | probe text-first: P(old kept) | KO-EN - KO-KO | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 0.034 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-RT - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 0.038 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-RT | 41 | 100.0 | 100.0 | -0.0 | [-0.0, +0.0] | 0.303 |
| PRIMARY: numeric | probe event-first: P(old kept) | mismatch - same | 41 | 93.4 | 92.6 | +0.8 | [+0.3, +1.5] | 0.008 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-EN | 41 | 93.8 | 93.6 | +0.2 | [-0.7, +1.1] | 0.664 |
| PRIMARY: numeric | probe event-first: P(old kept) | KO-EN - KO-KO | 41 | 93.0 | 91.5 | +1.5 | [+0.4, +2.5] | 0.007 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-RT - EN-EN | 41 | 93.7 | 93.6 | +0.0 | [-0.6, +0.7] | 0.903 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-RT | 41 | 93.8 | 93.7 | +0.2 | [-0.7, +1.0] | 0.718 |
| all | gen: old kept | mismatch - same | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | KO-EN - KO-KO | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-RT - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-RT | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | probe text-first: P(old kept) | mismatch - same | 49 | 100.0 | 100.0 | +0.0 | [-0.0, +0.0] | 0.198 |
| all | probe text-first: P(old kept) | EN-KO - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [-0.0, +0.0] | 0.793 |
| all | probe text-first: P(old kept) | KO-EN - KO-KO | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 0.033 |
| all | probe text-first: P(old kept) | EN-RT - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 0.035 |
| all | probe text-first: P(old kept) | EN-KO - EN-RT | 49 | 100.0 | 100.0 | -0.0 | [-0.0, +0.0] | 0.300 |
| all | probe event-first: P(old kept) | mismatch - same | 49 | 93.3 | 92.6 | +0.7 | [+0.1, +1.2] | 0.015 |
| all | probe event-first: P(old kept) | EN-KO - EN-EN | 49 | 93.7 | 93.8 | -0.1 | [-0.9, +0.8] | 0.842 |
| all | probe event-first: P(old kept) | KO-EN - KO-KO | 49 | 92.9 | 91.4 | +1.4 | [+0.6, +2.3] | 0.002 |
| all | probe event-first: P(old kept) | EN-RT - EN-EN | 49 | 93.7 | 93.8 | -0.1 | [-0.6, +0.5] | 0.865 |
| all | probe event-first: P(old kept) | EN-KO - EN-RT | 49 | 93.7 | 93.7 | -0.0 | [-0.9, +0.8] | 0.932 |

## Qwen/Qwen2.5-7B-Instruct | memory format: repr

Invalid generations: 54.7% of 245 (planned rule: >= 20% -> probe primary)

| condition | invalid % | gen: old kept % | gen: updated % | gen: deleted % | text-first: P(kept) % | text-first: mass | event-first: P(kept) % | event-first: mass |
|---|---|---|---|---|---|---|---|---|
| EN-EN | 59.2 | 45.0 | 55.0 | 0.0 | 66.8 | 1.00 | 45.1 | 1.00 |
| KO-KO | 42.9 | 64.3 | 35.7 | 0.0 | 76.4 | 1.00 | 57.5 | 1.00 |
| EN-KO | 71.4 | 50.0 | 50.0 | 0.0 | 84.8 | 1.00 | 63.1 | 1.00 |
| KO-EN | 51.0 | 75.0 | 25.0 | 0.0 | 81.5 | 1.00 | 58.0 | 1.00 |
| EN-RT | 49.0 | 48.0 | 52.0 | 0.0 | 62.5 | 1.00 | 44.2 | 1.00 |

Agreement with generation (valid outputs only):

| probe | n | both kept | both changed | gen changed, probe kept | gen kept, probe changed | agreement | kappa |
|---|---|---|---|---|---|---|---|
| text-first | 111 | 60 | 32 | 15 | 4 | 82.9% | 0.64 |
| event-first | 111 | 42 | 38 | 9 | 22 | 72.1% | 0.45 |

| subset | measure | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 22 | 65.9 | 54.5 | +11.4 | [-6.8, +29.5] | 0.371 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 6 | 50.0 | 50.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 16 | 68.8 | 56.2 | +12.5 | [-12.5, +37.5] | 0.621 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 16 | 43.8 | 50.0 | -6.2 | [-25.0, +12.5] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 8 | 50.0 | 37.5 | +12.5 | [+0.0, +37.5] | 1.000 |
| PRIMARY: numeric | probe text-first: P(old kept) | mismatch - same | 41 | 81.5 | 69.2 | +12.3 | [+5.8, +18.8] | 0.000 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-EN | 41 | 83.7 | 63.9 | +19.8 | [+9.6, +30.5] | 0.001 |
| PRIMARY: numeric | probe text-first: P(old kept) | KO-EN - KO-KO | 41 | 79.2 | 74.5 | +4.7 | [-5.5, +14.3] | 0.363 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-RT - EN-EN | 41 | 60.0 | 63.9 | -3.9 | [-14.3, +5.6] | 0.466 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-RT | 41 | 83.7 | 60.0 | +23.7 | [+13.9, +34.4] | 0.000 |
| PRIMARY: numeric | probe event-first: P(old kept) | mismatch - same | 41 | 57.1 | 47.4 | +9.7 | [+3.6, +15.9] | 0.004 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-EN | 41 | 60.5 | 41.3 | +19.2 | [+7.8, +30.8] | 0.003 |
| PRIMARY: numeric | probe event-first: P(old kept) | KO-EN - KO-KO | 41 | 53.8 | 53.5 | +0.3 | [-9.1, +9.3] | 0.949 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-RT - EN-EN | 41 | 40.5 | 41.3 | -0.8 | [-7.9, +6.0] | 0.822 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-RT | 41 | 60.5 | 40.5 | +20.0 | [+8.5, +32.3] | 0.002 |
| all | gen: old kept | mismatch - same | 26 | 67.3 | 57.7 | +9.6 | [-9.6, +28.8] | 0.460 |
| all | gen: old kept | EN-KO - EN-EN | 7 | 57.1 | 57.1 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | KO-EN - KO-KO | 17 | 70.6 | 58.8 | +11.8 | [-11.8, +35.3] | 0.628 |
| all | gen: old kept | EN-RT - EN-EN | 18 | 50.0 | 50.0 | +0.0 | [-22.2, +22.2] | 1.000 |
| all | gen: old kept | EN-KO - EN-RT | 9 | 55.6 | 44.4 | +11.1 | [+0.0, +33.3] | 1.000 |
| all | probe text-first: P(old kept) | mismatch - same | 49 | 83.2 | 71.6 | +11.6 | [+5.6, +17.6] | 0.000 |
| all | probe text-first: P(old kept) | EN-KO - EN-EN | 49 | 84.8 | 66.8 | +18.0 | [+8.4, +27.9] | 0.001 |
| all | probe text-first: P(old kept) | KO-EN - KO-KO | 49 | 81.5 | 76.4 | +5.2 | [-3.3, +12.8] | 0.243 |
| all | probe text-first: P(old kept) | EN-RT - EN-EN | 49 | 62.5 | 66.8 | -4.3 | [-13.3, +4.4] | 0.352 |
| all | probe text-first: P(old kept) | EN-KO - EN-RT | 49 | 84.8 | 62.5 | +22.3 | [+13.7, +31.3] | 0.000 |
| all | probe event-first: P(old kept) | mismatch - same | 49 | 60.6 | 51.3 | +9.3 | [+3.9, +14.6] | 0.001 |
| all | probe event-first: P(old kept) | EN-KO - EN-EN | 49 | 63.1 | 45.1 | +18.0 | [+7.9, +27.7] | 0.000 |
| all | probe event-first: P(old kept) | KO-EN - KO-KO | 49 | 58.0 | 57.5 | +0.6 | [-6.9, +8.1] | 0.895 |
| all | probe event-first: P(old kept) | EN-RT - EN-EN | 49 | 44.2 | 45.1 | -0.9 | [-6.8, +5.2] | 0.782 |
| all | probe event-first: P(old kept) | EN-KO - EN-RT | 49 | 63.1 | 44.2 | +18.9 | [+8.9, +28.3] | 0.000 |

## Qwen/Qwen2.5-7B-Instruct | memory format: json

Invalid generations: 2.0% of 245 (planned rule: >= 20% -> probe primary)

| condition | invalid % | gen: old kept % | gen: updated % | gen: deleted % | text-first: P(kept) % | text-first: mass | event-first: P(kept) % | event-first: mass |
|---|---|---|---|---|---|---|---|---|
| EN-EN | 0.0 | 63.3 | 36.7 | 0.0 | 70.4 | 1.00 | 46.7 | 1.00 |
| KO-KO | 4.1 | 68.1 | 31.9 | 0.0 | 80.8 | 1.00 | 56.8 | 1.00 |
| EN-KO | 0.0 | 77.6 | 22.4 | 0.0 | 88.3 | 1.00 | 62.0 | 1.00 |
| KO-EN | 6.1 | 80.4 | 19.6 | 0.0 | 86.4 | 1.00 | 59.0 | 1.00 |
| EN-RT | 0.0 | 57.1 | 42.9 | 0.0 | 63.9 | 1.00 | 45.9 | 1.00 |

Agreement with generation (valid outputs only):

| probe | n | both kept | both changed | gen changed, probe kept | gen kept, probe changed | agreement | kappa |
|---|---|---|---|---|---|---|---|
| text-first | 240 | 162 | 46 | 28 | 4 | 86.7% | 0.66 |
| event-first | 240 | 114 | 62 | 12 | 52 | 73.3% | 0.46 |

| subset | measure | contrast | items | A % | B % | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 41 | 75.6 | 61.0 | +14.6 | [+2.4, +26.8] | 0.040 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 41 | 73.2 | 58.5 | +14.6 | [-2.4, +31.7] | 0.180 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 38 | 76.3 | 63.2 | +13.2 | [-2.6, +28.9] | 0.227 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 41 | 53.7 | 58.5 | -4.9 | [-22.0, +9.8] | 0.772 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 41 | 73.2 | 53.7 | +19.5 | [+9.8, +31.7] | 0.008 |
| PRIMARY: numeric | probe text-first: P(old kept) | mismatch - same | 41 | 85.5 | 73.5 | +12.1 | [+6.3, +17.9] | 0.000 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-EN | 41 | 86.8 | 67.5 | +19.3 | [+9.6, +29.8] | 0.001 |
| PRIMARY: numeric | probe text-first: P(old kept) | KO-EN - KO-KO | 41 | 84.2 | 79.4 | +4.8 | [-2.9, +12.3] | 0.247 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-RT - EN-EN | 41 | 60.9 | 67.5 | -6.5 | [-15.5, +1.8] | 0.173 |
| PRIMARY: numeric | probe text-first: P(old kept) | EN-KO - EN-RT | 41 | 86.8 | 60.9 | +25.9 | [+15.7, +37.0] | 0.000 |
| PRIMARY: numeric | probe event-first: P(old kept) | mismatch - same | 41 | 56.2 | 46.8 | +9.4 | [+3.2, +15.4] | 0.006 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-EN | 41 | 58.5 | 41.6 | +16.9 | [+4.8, +28.6] | 0.008 |
| PRIMARY: numeric | probe event-first: P(old kept) | KO-EN - KO-KO | 41 | 53.8 | 51.9 | +1.9 | [-7.0, +10.6] | 0.673 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-RT - EN-EN | 41 | 40.5 | 41.6 | -1.2 | [-8.5, +5.8] | 0.757 |
| PRIMARY: numeric | probe event-first: P(old kept) | EN-KO - EN-RT | 41 | 58.5 | 40.5 | +18.0 | [+5.8, +30.3] | 0.006 |
| all | gen: old kept | mismatch - same | 49 | 79.6 | 65.3 | +14.3 | [+3.1, +24.5] | 0.017 |
| all | gen: old kept | EN-KO - EN-EN | 49 | 77.6 | 63.3 | +14.3 | [+0.0, +28.6] | 0.118 |
| all | gen: old kept | KO-EN - KO-KO | 46 | 80.4 | 67.4 | +13.0 | [+0.0, +26.1] | 0.146 |
| all | gen: old kept | EN-RT - EN-EN | 49 | 57.1 | 63.3 | -6.1 | [-20.4, +8.2] | 0.579 |
| all | gen: old kept | EN-KO - EN-RT | 49 | 77.6 | 57.1 | +20.4 | [+10.2, +32.7] | 0.002 |
| all | probe text-first: P(old kept) | mismatch - same | 49 | 87.3 | 75.6 | +11.7 | [+6.5, +17.0] | 0.000 |
| all | probe text-first: P(old kept) | EN-KO - EN-EN | 49 | 88.3 | 70.4 | +17.9 | [+8.4, +27.7] | 0.000 |
| all | probe text-first: P(old kept) | KO-EN - KO-KO | 49 | 86.4 | 80.8 | +5.6 | [-1.3, +12.2] | 0.132 |
| all | probe text-first: P(old kept) | EN-RT - EN-EN | 49 | 63.9 | 70.4 | -6.5 | [-14.8, +1.8] | 0.131 |
| all | probe text-first: P(old kept) | EN-KO - EN-RT | 49 | 88.3 | 63.9 | +24.4 | [+15.1, +34.0] | 0.000 |
| all | probe event-first: P(old kept) | mismatch - same | 49 | 60.5 | 51.8 | +8.8 | [+3.4, +14.0] | 0.002 |
| all | probe event-first: P(old kept) | EN-KO - EN-EN | 49 | 62.0 | 46.7 | +15.3 | [+4.8, +25.0] | 0.005 |
| all | probe event-first: P(old kept) | KO-EN - KO-KO | 49 | 59.0 | 56.8 | +2.2 | [-5.0, +9.2] | 0.562 |
| all | probe event-first: P(old kept) | EN-RT - EN-EN | 49 | 45.9 | 46.7 | -0.9 | [-6.9, +5.4] | 0.788 |
| all | probe event-first: P(old kept) | EN-KO - EN-RT | 49 | 62.0 | 45.9 | +16.2 | [+5.4, +25.4] | 0.003 |

