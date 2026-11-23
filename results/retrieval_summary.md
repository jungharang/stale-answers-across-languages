# Analysis II (retrieval): results

Units per haystack: 468

| condition | rank inversion | Recall@5 | Recall@10 | mean rank (new) | mean rank (old) |
|---|---|---|---|---|---|
| EN-EN-EN | 63.3% | 98.0% | 98.0% | 1.9 | 1.6 |
| KO-KO-KO | 57.1% | 98.0% | 100.0% | 1.7 | 1.6 |
| EN-KO-EN | 69.4% | 93.9% | 98.0% | 2.4 | 1.5 |
| KO-EN-KO | 89.8% | 95.9% | 100.0% | 2.3 | 1.3 |
| EN-RT-EN | 63.3% | 98.0% | 100.0% | 1.8 | 1.6 |

| subset | metric | contrast | items | A | B | A - B | 95% CI | p (perm.) |
|---|---|---|---|---|---|---|---|---|
| PRIMARY: numeric | rank inversion | mismatch - same | 41 | 80.5 | 59.8 | +20.7 | [+9.8, +32.9] | 0.002 |
| PRIMARY: numeric | rank inversion | EN-KO-EN - EN-EN-EN | 41 | 68.3 | 63.4 | +4.9 | [-9.8, +22.0] | 0.775 |
| PRIMARY: numeric | rank inversion | KO-EN-KO - KO-KO-KO | 41 | 92.7 | 56.1 | +36.6 | [+22.0, +51.2] | 0.000 |
| PRIMARY: numeric | rank inversion | round-trip - EN-EN-EN | 41 | 61.0 | 63.4 | -2.4 | [-17.1, +12.2] | 1.000 |
| PRIMARY: numeric | rank inversion | EN-KO-EN - round-trip | 41 | 68.3 | 61.0 | +7.3 | [-7.3, +22.0] | 0.510 |
| PRIMARY: numeric | Recall@5 (new) | mismatch - same | 41 | 98.8 | 100.0 | -1.2 | [-3.7, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@5 (new) | EN-KO-EN - EN-EN-EN | 41 | 97.6 | 100.0 | -2.4 | [-7.3, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@5 (new) | KO-EN-KO - KO-KO-KO | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@5 (new) | round-trip - EN-EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@5 (new) | EN-KO-EN - round-trip | 41 | 97.6 | 100.0 | -2.4 | [-7.3, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@10 (new) | mismatch - same | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@10 (new) | EN-KO-EN - EN-EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@10 (new) | KO-EN-KO - KO-KO-KO | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@10 (new) | round-trip - EN-EN-EN | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | Recall@10 (new) | EN-KO-EN - round-trip | 41 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| PRIMARY: numeric | sim(new) - sim(old) | mismatch - same | 41 | -0.073 | -0.022 | -0.051 | [-0.060, -0.042] | 0.000 |
| PRIMARY: numeric | sim(new) - sim(old) | EN-KO-EN - EN-EN-EN | 41 | -0.059 | -0.029 | -0.030 | [-0.045, -0.015] | 0.001 |
| PRIMARY: numeric | sim(new) - sim(old) | KO-EN-KO - KO-KO-KO | 41 | -0.086 | -0.014 | -0.071 | [-0.087, -0.056] | 0.000 |
| PRIMARY: numeric | sim(new) - sim(old) | round-trip - EN-EN-EN | 41 | -0.031 | -0.029 | -0.002 | [-0.011, +0.007] | 0.708 |
| PRIMARY: numeric | sim(new) - sim(old) | EN-KO-EN - round-trip | 41 | -0.059 | -0.031 | -0.028 | [-0.042, -0.014] | 0.001 |
| all | rank inversion | mismatch - same | 49 | 79.6 | 60.2 | +19.4 | [+9.2, +29.6] | 0.001 |
| all | rank inversion | EN-KO-EN - EN-EN-EN | 49 | 69.4 | 63.3 | +6.1 | [-8.2, +20.4] | 0.581 |
| all | rank inversion | KO-EN-KO - KO-KO-KO | 49 | 89.8 | 57.1 | +32.7 | [+20.4, +44.9] | 0.000 |
| all | rank inversion | round-trip - EN-EN-EN | 49 | 63.3 | 63.3 | +0.0 | [-12.2, +12.2] | 1.000 |
| all | rank inversion | EN-KO-EN - round-trip | 49 | 69.4 | 63.3 | +6.1 | [-6.1, +18.4] | 0.505 |
| all | Recall@5 (new) | mismatch - same | 49 | 94.9 | 98.0 | -3.1 | [-7.1, +0.0] | 0.247 |
| all | Recall@5 (new) | EN-KO-EN - EN-EN-EN | 49 | 93.9 | 98.0 | -4.1 | [-10.2, +0.0] | 0.494 |
| all | Recall@5 (new) | KO-EN-KO - KO-KO-KO | 49 | 95.9 | 98.0 | -2.0 | [-6.1, +0.0] | 1.000 |
| all | Recall@5 (new) | round-trip - EN-EN-EN | 49 | 98.0 | 98.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | Recall@5 (new) | EN-KO-EN - round-trip | 49 | 93.9 | 98.0 | -4.1 | [-10.2, +0.0] | 0.494 |
| all | Recall@10 (new) | mismatch - same | 49 | 99.0 | 99.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | Recall@10 (new) | EN-KO-EN - EN-EN-EN | 49 | 98.0 | 98.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | Recall@10 (new) | KO-EN-KO - KO-KO-KO | 49 | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | 1.000 |
| all | Recall@10 (new) | round-trip - EN-EN-EN | 49 | 100.0 | 98.0 | +2.0 | [+0.0, +6.1] | 1.000 |
| all | Recall@10 (new) | EN-KO-EN - round-trip | 49 | 98.0 | 100.0 | -2.0 | [-6.1, +0.0] | 1.000 |
| all | sim(new) - sim(old) | mismatch - same | 49 | -0.068 | -0.018 | -0.050 | [-0.059, -0.041] | 0.000 |
| all | sim(new) - sim(old) | EN-KO-EN - EN-EN-EN | 49 | -0.057 | -0.024 | -0.033 | [-0.047, -0.019] | 0.000 |
| all | sim(new) - sim(old) | KO-EN-KO - KO-KO-KO | 49 | -0.078 | -0.011 | -0.067 | [-0.081, -0.053] | 0.000 |
| all | sim(new) - sim(old) | round-trip - EN-EN-EN | 49 | -0.026 | -0.024 | -0.002 | [-0.010, +0.006] | 0.623 |
| all | sim(new) - sim(old) | EN-KO-EN - round-trip | 49 | -0.057 | -0.026 | -0.031 | [-0.044, -0.019] | 0.000 |
