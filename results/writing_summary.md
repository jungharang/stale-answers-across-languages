# Analysis I (writing): results

## Qwen/Qwen2.5-1.5B-Instruct

Invalid generations: 16.7% of 245 -> primary measure: gen

| condition | invalid | old kept (gen) | old updated | old deleted | both kept (gen) | P(UPDATE) | P(DELETE) | P(NONE) | P(ADD) | probe mass |
|---|---|---|---|---|---|---|---|---|---|---|
| EN-EN | 10.2% | 100.0% | 0.0% | 0.0% | 93.2% | 3.7% | 0.6% | 65.2% | 30.5% | 0.99 |
| KO-KO | 12.2% | 100.0% | 0.0% | 0.0% | 79.1% | 5.5% | 0.5% | 66.2% | 27.9% | 0.99 |
| EN-KO | 57.1% | 100.0% | 0.0% | 0.0% | 81.0% | 3.5% | 0.5% | 69.7% | 26.2% | 0.99 |
| KO-EN | 0.0% | 100.0% | 0.0% | 0.0% | 89.8% | 5.8% | 0.6% | 57.8% | 35.8% | 0.99 |
| EN-RT | 4.1% | 100.0% | 0.0% | 0.0% | 87.2% | 3.7% | 0.6% | 68.4% | 27.3% | 0.99 |

| subset | metric | contrast | items | A | B | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 17 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 36 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 36 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 18 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: both kept | mismatch - same | 41 | 87.8 | 84.1 | +3.7 | [-8.5, +15.9] | 0.691 |
| PRIMARY: numeric | gen: both kept | EN-KO - EN-EN | 17 | 88.2 | 100.0 | -11.8 | [-29.4, +0.0] | 0.506 |
| PRIMARY: numeric | gen: both kept | KO-EN - KO-KO | 36 | 86.1 | 77.8 | +8.3 | [-8.3, +25.0] | 0.503 |
| PRIMARY: numeric | gen: both kept | EN-RT - EN-EN | 36 | 88.9 | 91.7 | -2.8 | [-11.1, +5.6] | 1.000 |
| PRIMARY: numeric | gen: both kept | EN-KO - EN-RT | 18 | 88.9 | 88.9 | +0.0 | [-22.2, +22.2] | 1.000 |
| PRIMARY: numeric | probe: P(old kept) | mismatch - same | 41 | 94.9 | 94.9 | -0.0 | [-0.2, +0.2] | 0.872 |
| PRIMARY: numeric | probe: P(old kept) | EN-KO - EN-EN | 41 | 96.0 | 95.7 | +0.3 | [-0.0, +0.7] | 0.113 |
| PRIMARY: numeric | probe: P(old kept) | KO-EN - KO-KO | 41 | 93.7 | 94.0 | -0.4 | [-0.8, +0.0] | 0.098 |
| PRIMARY: numeric | probe: P(old kept) | EN-RT - EN-EN | 41 | 95.8 | 95.7 | +0.0 | [-0.1, +0.2] | 0.616 |
| PRIMARY: numeric | probe: P(old kept) | EN-KO - EN-RT | 41 | 96.0 | 95.8 | +0.3 | [-0.0, +0.6] | 0.128 |
| all | gen: old kept | mismatch - same | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-EN | 20 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | KO-EN - KO-KO | 43 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-RT - EN-EN | 43 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-RT | 21 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: both kept | mismatch - same | 49 | 87.8 | 85.7 | +2.0 | [-8.2, +13.3] | 0.855 |
| all | gen: both kept | EN-KO - EN-EN | 20 | 80.0 | 100.0 | -20.0 | [-40.0, -5.0] | 0.121 |
| all | gen: both kept | KO-EN - KO-KO | 43 | 88.4 | 79.1 | +9.3 | [-4.7, +23.3] | 0.340 |
| all | gen: both kept | EN-RT - EN-EN | 43 | 86.0 | 93.0 | -7.0 | [-16.3, +2.3] | 0.366 |
| all | gen: both kept | EN-KO - EN-RT | 21 | 81.0 | 81.0 | +0.0 | [-23.8, +23.8] | 1.000 |
| all | probe: P(old kept) | mismatch - same | 49 | 94.8 | 94.8 | -0.1 | [-0.3, +0.2] | 0.603 |
| all | probe: P(old kept) | EN-KO - EN-EN | 49 | 95.9 | 95.6 | +0.3 | [-0.0, +0.6] | 0.081 |
| all | probe: P(old kept) | KO-EN - KO-KO | 49 | 93.6 | 94.0 | -0.4 | [-0.8, -0.0] | 0.044 |
| all | probe: P(old kept) | EN-RT - EN-EN | 49 | 95.7 | 95.6 | +0.1 | [-0.1, +0.2] | 0.524 |
| all | probe: P(old kept) | EN-KO - EN-RT | 49 | 95.9 | 95.7 | +0.2 | [-0.0, +0.6] | 0.135 |

## Qwen/Qwen2.5-3B-Instruct

Invalid generations: 55.5% of 245 -> primary measure: probe

| condition | invalid | old kept (gen) | old updated | old deleted | both kept (gen) | P(UPDATE) | P(DELETE) | P(NONE) | P(ADD) | probe mass |
|---|---|---|---|---|---|---|---|---|---|---|
| EN-EN | 61.2% | 100.0% | 0.0% | 0.0% | 94.7% | 0.0% | 0.0% | 99.9% | 0.1% | 1.00 |
| KO-KO | 40.8% | 96.6% | 3.4% | 0.0% | 93.1% | 0.1% | 0.0% | 99.2% | 0.7% | 1.00 |
| EN-KO | 65.3% | 100.0% | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% | 99.8% | 0.2% | 1.00 |
| KO-EN | 46.9% | 100.0% | 0.0% | 0.0% | 100.0% | 0.1% | 0.0% | 99.9% | 0.1% | 1.00 |
| EN-RT | 63.3% | 100.0% | 0.0% | 0.0% | 94.4% | 0.0% | 0.0% | 99.9% | 0.1% | 1.00 |

| subset | metric | contrast | items | A | B | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 23 | 100.0 | 95.7 | +4.3 | [+0.0, +13.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 11 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 20 | 100.0 | 95.0 | +5.0 | [+0.0, +15.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 11 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: both kept | mismatch - same | 23 | 100.0 | 95.7 | +4.3 | [+0.0, +13.0] | 1.000 |
| PRIMARY: numeric | gen: both kept | EN-KO - EN-EN | 11 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: both kept | KO-EN - KO-KO | 20 | 100.0 | 95.0 | +5.0 | [+0.0, +15.0] | 1.000 |
| PRIMARY: numeric | gen: both kept | EN-RT - EN-EN | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: both kept | EN-KO - EN-RT | 11 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | probe: P(old kept) | mismatch - same | 41 | 100.0 | 99.9 | +0.0 | [-0.0, +0.1] | 0.108 |
| PRIMARY: numeric | probe: P(old kept) | EN-KO - EN-EN | 41 | 100.0 | 100.0 | -0.0 | [-0.0, +0.0] | 0.818 |
| PRIMARY: numeric | probe: P(old kept) | KO-EN - KO-KO | 41 | 99.9 | 99.9 | +0.1 | [+0.0, +0.2] | 0.016 |
| PRIMARY: numeric | probe: P(old kept) | EN-RT - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 0.018 |
| PRIMARY: numeric | probe: P(old kept) | EN-KO - EN-RT | 41 | 100.0 | 100.0 | -0.0 | [-0.0, -0.0] | 0.100 |
| all | gen: old kept | mismatch - same | 26 | 100.0 | 96.2 | +3.8 | [+0.0, +11.5] | 1.000 |
| all | gen: old kept | EN-KO - EN-EN | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | KO-EN - KO-KO | 23 | 100.0 | 95.7 | +4.3 | [+0.0, +13.0] | 1.000 |
| all | gen: old kept | EN-RT - EN-EN | 17 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | EN-KO - EN-RT | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: both kept | mismatch - same | 26 | 100.0 | 96.2 | +3.8 | [+0.0, +11.5] | 1.000 |
| all | gen: both kept | EN-KO - EN-EN | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: both kept | KO-EN - KO-KO | 23 | 100.0 | 95.7 | +4.3 | [+0.0, +13.0] | 1.000 |
| all | gen: both kept | EN-RT - EN-EN | 17 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: both kept | EN-KO - EN-RT | 14 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | probe: P(old kept) | mismatch - same | 49 | 100.0 | 99.9 | +0.0 | [-0.0, +0.1] | 0.097 |
| all | probe: P(old kept) | EN-KO - EN-EN | 49 | 100.0 | 100.0 | -0.0 | [-0.0, +0.0] | 0.838 |
| all | probe: P(old kept) | KO-EN - KO-KO | 49 | 99.9 | 99.9 | +0.1 | [+0.0, +0.1] | 0.011 |
| all | probe: P(old kept) | EN-RT - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 0.018 |
| all | probe: P(old kept) | EN-KO - EN-RT | 49 | 100.0 | 100.0 | -0.0 | [-0.0, +0.0] | 0.098 |

## Qwen/Qwen2.5-7B-Instruct

Invalid generations: 54.7% of 245 -> primary measure: probe

| condition | invalid | old kept (gen) | old updated | old deleted | both kept (gen) | P(UPDATE) | P(DELETE) | P(NONE) | P(ADD) | probe mass |
|---|---|---|---|---|---|---|---|---|---|---|
| EN-EN | 59.2% | 45.0% | 55.0% | 0.0% | 45.0% | 33.2% | 0.0% | 66.8% | 0.0% | 1.00 |
| KO-KO | 42.9% | 64.3% | 35.7% | 0.0% | 64.3% | 23.6% | 0.0% | 76.2% | 0.2% | 1.00 |
| EN-KO | 71.4% | 50.0% | 50.0% | 0.0% | 50.0% | 15.2% | 0.0% | 84.7% | 0.1% | 1.00 |
| KO-EN | 51.0% | 75.0% | 25.0% | 0.0% | 75.0% | 18.5% | 0.0% | 81.2% | 0.3% | 1.00 |
| EN-RT | 49.0% | 48.0% | 52.0% | 0.0% | 48.0% | 37.4% | 0.0% | 62.4% | 0.2% | 1.00 |

| subset | metric | contrast | items | A | B | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | gen: old kept | mismatch - same | 22 | 65.9 | 54.5 | +11.4 | [-6.8, +29.5] | 0.371 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-EN | 6 | 50.0 | 50.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: old kept | KO-EN - KO-KO | 16 | 68.8 | 56.2 | +12.5 | [-12.5, +37.5] | 0.621 |
| PRIMARY: numeric | gen: old kept | EN-RT - EN-EN | 16 | 43.8 | 50.0 | -6.2 | [-25.0, +12.5] | 1.000 |
| PRIMARY: numeric | gen: old kept | EN-KO - EN-RT | 8 | 50.0 | 37.5 | +12.5 | [+0.0, +37.5] | 1.000 |
| PRIMARY: numeric | gen: both kept | mismatch - same | 22 | 65.9 | 54.5 | +11.4 | [-6.8, +29.5] | 0.371 |
| PRIMARY: numeric | gen: both kept | EN-KO - EN-EN | 6 | 50.0 | 50.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | gen: both kept | KO-EN - KO-KO | 16 | 68.8 | 56.2 | +12.5 | [-12.5, +37.5] | 0.621 |
| PRIMARY: numeric | gen: both kept | EN-RT - EN-EN | 16 | 43.8 | 50.0 | -6.2 | [-25.0, +12.5] | 1.000 |
| PRIMARY: numeric | gen: both kept | EN-KO - EN-RT | 8 | 50.0 | 37.5 | +12.5 | [+0.0, +37.5] | 1.000 |
| PRIMARY: numeric | probe: P(old kept) | mismatch - same | 41 | 81.5 | 69.2 | +12.3 | [+5.8, +18.8] | 0.000 |
| PRIMARY: numeric | probe: P(old kept) | EN-KO - EN-EN | 41 | 83.7 | 63.9 | +19.8 | [+9.6, +30.5] | 0.001 |
| PRIMARY: numeric | probe: P(old kept) | KO-EN - KO-KO | 41 | 79.2 | 74.5 | +4.7 | [-5.5, +14.3] | 0.363 |
| PRIMARY: numeric | probe: P(old kept) | EN-RT - EN-EN | 41 | 60.0 | 63.9 | -3.9 | [-14.3, +5.6] | 0.466 |
| PRIMARY: numeric | probe: P(old kept) | EN-KO - EN-RT | 41 | 83.7 | 60.0 | +23.7 | [+13.9, +34.4] | 0.000 |
| all | gen: old kept | mismatch - same | 26 | 67.3 | 57.7 | +9.6 | [-9.6, +28.8] | 0.460 |
| all | gen: old kept | EN-KO - EN-EN | 7 | 57.1 | 57.1 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: old kept | KO-EN - KO-KO | 17 | 70.6 | 58.8 | +11.8 | [-11.8, +35.3] | 0.628 |
| all | gen: old kept | EN-RT - EN-EN | 18 | 50.0 | 50.0 | +0.0 | [-22.2, +22.2] | 1.000 |
| all | gen: old kept | EN-KO - EN-RT | 9 | 55.6 | 44.4 | +11.1 | [+0.0, +33.3] | 1.000 |
| all | gen: both kept | mismatch - same | 26 | 67.3 | 57.7 | +9.6 | [-9.6, +28.8] | 0.460 |
| all | gen: both kept | EN-KO - EN-EN | 7 | 57.1 | 57.1 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | gen: both kept | KO-EN - KO-KO | 17 | 70.6 | 58.8 | +11.8 | [-11.8, +35.3] | 0.628 |
| all | gen: both kept | EN-RT - EN-EN | 18 | 50.0 | 50.0 | +0.0 | [-22.2, +22.2] | 1.000 |
| all | gen: both kept | EN-KO - EN-RT | 9 | 55.6 | 44.4 | +11.1 | [+0.0, +33.3] | 1.000 |
| all | probe: P(old kept) | mismatch - same | 49 | 83.2 | 71.6 | +11.6 | [+5.6, +17.6] | 0.000 |
| all | probe: P(old kept) | EN-KO - EN-EN | 49 | 84.8 | 66.8 | +18.0 | [+8.4, +27.9] | 0.001 |
| all | probe: P(old kept) | KO-EN - KO-KO | 49 | 81.5 | 76.4 | +5.2 | [-3.3, +12.8] | 0.243 |
| all | probe: P(old kept) | EN-RT - EN-EN | 49 | 62.5 | 66.8 | -4.3 | [-13.3, +4.4] | 0.352 |
| all | probe: P(old kept) | EN-KO - EN-RT | 49 | 84.8 | 62.5 | +22.3 | [+13.7, +31.3] | 0.000 |

