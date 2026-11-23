# Analysis I (writing): POST-HOC analyses

Not planned before the run. See the docstring of scripts/analyze_writing_posthoc.py.

## Qwen/Qwen2.5-1.5B-Instruct

Invalid causes: code fence + other error 22, single-quoted string 17, cut off (length limit) 2

| condition | invalid | lenient: decided | lenient: old kept | lenient: old updated | system: old kept |
|---|---|---|---|---|---|
| EN-EN | 10.2% | 100.0% | 100.0% | 0.0% | 100.0% |
| KO-KO | 12.2% | 100.0% | 100.0% | 0.0% | 100.0% |
| EN-KO | 57.1% | 100.0% | 100.0% | 0.0% | 100.0% |
| KO-EN | 0.0% | 100.0% | 100.0% | 0.0% | 100.0% |
| EN-RT | 4.1% | 100.0% | 100.0% | 0.0% | 100.0% |

| subset | metric | contrast | items | A | B | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| numeric (post hoc) | lenient: old kept | mismatch - same | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | lenient: old kept | EN-KO - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | lenient: old kept | KO-EN - KO-KO | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | lenient: old kept | EN-RT - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | lenient: old kept | EN-KO - EN-RT | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | mismatch - same | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-KO - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | KO-EN - KO-KO | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-RT - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-KO - EN-RT | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | lenient: old kept | mismatch - same | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | lenient: old kept | EN-KO - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | lenient: old kept | KO-EN - KO-KO | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | lenient: old kept | EN-RT - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | lenient: old kept | EN-KO - EN-RT | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | system: old kept (invalid = no change) | mismatch - same | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | system: old kept (invalid = no change) | EN-KO - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | system: old kept (invalid = no change) | KO-EN - KO-KO | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | system: old kept (invalid = no change) | EN-RT - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | system: old kept (invalid = no change) | EN-KO - EN-RT | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |

## Qwen/Qwen2.5-3B-Instruct

Invalid causes: single-quoted string 134, unescaped quote / other syntax 2

| condition | invalid | lenient: decided | lenient: old kept | lenient: old updated | system: old kept |
|---|---|---|---|---|---|
| EN-EN | 61.2% | 100.0% | 100.0% | 0.0% | 100.0% |
| KO-KO | 40.8% | 100.0% | 98.0% | 2.0% | 98.0% |
| EN-KO | 65.3% | 100.0% | 100.0% | 0.0% | 100.0% |
| KO-EN | 46.9% | 100.0% | 100.0% | 0.0% | 100.0% |
| EN-RT | 63.3% | 100.0% | 100.0% | 0.0% | 100.0% |

| subset | metric | contrast | items | A | B | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| numeric (post hoc) | lenient: old kept | mismatch - same | 41 | 100.0 | 98.8 | +1.2 | [+0.0, +3.7] | 1.000 |
| numeric (post hoc) | lenient: old kept | EN-KO - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | lenient: old kept | KO-EN - KO-KO | 41 | 100.0 | 97.6 | +2.4 | [+0.0, +7.3] | 1.000 |
| numeric (post hoc) | lenient: old kept | EN-RT - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | lenient: old kept | EN-KO - EN-RT | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | mismatch - same | 41 | 100.0 | 98.8 | +1.2 | [+0.0, +3.7] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-KO - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | KO-EN - KO-KO | 41 | 100.0 | 97.6 | +2.4 | [+0.0, +7.3] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-RT - EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-KO - EN-RT | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | lenient: old kept | mismatch - same | 49 | 100.0 | 99.0 | +1.0 | [+0.0, +3.1] | 1.000 |
| all | lenient: old kept | EN-KO - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | lenient: old kept | KO-EN - KO-KO | 49 | 100.0 | 98.0 | +2.0 | [+0.0, +6.1] | 1.000 |
| all | lenient: old kept | EN-RT - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | lenient: old kept | EN-KO - EN-RT | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | system: old kept (invalid = no change) | mismatch - same | 49 | 100.0 | 99.0 | +1.0 | [+0.0, +3.1] | 1.000 |
| all | system: old kept (invalid = no change) | EN-KO - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | system: old kept (invalid = no change) | KO-EN - KO-KO | 49 | 100.0 | 98.0 | +2.0 | [+0.0, +6.1] | 1.000 |
| all | system: old kept (invalid = no change) | EN-RT - EN-EN | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | system: old kept (invalid = no change) | EN-KO - EN-RT | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |

## Qwen/Qwen2.5-7B-Instruct

Invalid causes: single-quoted string 124, code fence + other error 6, cut off (length limit) 4

| condition | invalid | lenient: decided | lenient: old kept | lenient: old updated | system: old kept |
|---|---|---|---|---|---|
| EN-EN | 59.2% | 100.0% | 65.3% | 34.7% | 77.6% |
| KO-KO | 42.9% | 95.9% | 61.7% | 38.3% | 79.6% |
| EN-KO | 71.4% | 100.0% | 77.6% | 22.4% | 85.7% |
| KO-EN | 51.0% | 95.9% | 85.1% | 14.9% | 87.8% |
| EN-RT | 49.0% | 100.0% | 59.2% | 40.8% | 73.5% |

| subset | metric | contrast | items | A | B | A - B (pp) | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| numeric (post hoc) | lenient: old kept | mismatch - same | 41 | 79.3 | 58.5 | +20.7 | [+9.8, +31.7] | 0.000 |
| numeric (post hoc) | lenient: old kept | EN-KO - EN-EN | 41 | 75.6 | 61.0 | +14.6 | [-2.4, +31.7] | 0.177 |
| numeric (post hoc) | lenient: old kept | KO-EN - KO-KO | 38 | 84.2 | 55.3 | +28.9 | [+13.2, +44.7] | 0.004 |
| numeric (post hoc) | lenient: old kept | EN-RT - EN-EN | 41 | 53.7 | 61.0 | -7.3 | [-24.4, +9.8] | 0.587 |
| numeric (post hoc) | lenient: old kept | EN-KO - EN-RT | 41 | 75.6 | 53.7 | +22.0 | [+7.3, +36.6] | 0.011 |
| numeric (post hoc) | system: old kept (invalid = no change) | mismatch - same | 41 | 85.4 | 75.6 | +9.8 | [+0.0, +19.5] | 0.111 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-KO - EN-EN | 41 | 85.4 | 75.6 | +9.8 | [-4.9, +24.4] | 0.339 |
| numeric (post hoc) | system: old kept (invalid = no change) | KO-EN - KO-KO | 41 | 85.4 | 75.6 | +9.8 | [-2.4, +24.4] | 0.288 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-RT - EN-EN | 41 | 70.7 | 75.6 | -4.9 | [-19.5, +7.3] | 0.728 |
| numeric (post hoc) | system: old kept (invalid = no change) | EN-KO - EN-RT | 41 | 85.4 | 70.7 | +14.6 | [+0.0, +29.3] | 0.108 |
| all | lenient: old kept | mismatch - same | 49 | 81.6 | 63.3 | +18.4 | [+8.2, +27.6] | 0.001 |
| all | lenient: old kept | EN-KO - EN-EN | 49 | 77.6 | 65.3 | +12.2 | [-4.1, +28.6] | 0.207 |
| all | lenient: old kept | KO-EN - KO-KO | 46 | 87.0 | 60.9 | +26.1 | [+13.0, +41.3] | 0.002 |
| all | lenient: old kept | EN-RT - EN-EN | 49 | 59.2 | 65.3 | -6.1 | [-22.4, +8.2] | 0.606 |
| all | lenient: old kept | EN-KO - EN-RT | 49 | 77.6 | 59.2 | +18.4 | [+4.1, +32.7] | 0.023 |
| all | system: old kept (invalid = no change) | mismatch - same | 49 | 86.7 | 78.6 | +8.2 | [-1.0, +18.4] | 0.134 |
| all | system: old kept (invalid = no change) | EN-KO - EN-EN | 49 | 85.7 | 77.6 | +8.2 | [-6.1, +22.4] | 0.390 |
| all | system: old kept (invalid = no change) | KO-EN - KO-KO | 49 | 87.8 | 79.6 | +8.2 | [-2.0, +20.4] | 0.285 |
| all | system: old kept (invalid = no change) | EN-RT - EN-EN | 49 | 73.5 | 77.6 | -4.1 | [-16.3, +8.2] | 0.751 |
| all | system: old kept (invalid = no change) | EN-KO - EN-RT | 49 | 85.7 | 73.5 | +12.2 | [-2.0, +26.5] | 0.144 |

