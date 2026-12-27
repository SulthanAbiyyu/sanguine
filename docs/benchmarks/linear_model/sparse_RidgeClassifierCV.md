---
schema: sanguine-bench/v1
case: sparse_RidgeClassifierCV
module: linear_model
features: linear_model.RidgeClassifierCV
workload: 10000 rows, 300 columns, 20 values a row, 3 penalties, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 4.66e-15
max_rel_error: 4.66e-15
heap_allocs_per_run: 502
heap_bytes_per_run: 25254984
---

# sparse_RidgeClassifierCV

10000 rows, 300 columns, 20 values a row, 3 penalties, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.9095 | 18.4247 | 20.25 | 19.4579 | 99.7835 | 307.52 | 56.7586 | 18.3281 | 2.92188 |
| sklearn | 7 | 47.8778 | 47.3372 | 49.5955 | 14.5789 | 30.2551 | 548.979 | 162.629 | 173.641 | 27.25 |
| sklearn_1t | 7 | 44.8396 | 43.8291 | 45.6741 | 0 | 0 | 535.325 | 162.767 | 173.125 | 26.7031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.40477 | 2.25217 |
| cpu_ms | 0.749253 | 0 |
| minstructions | 1.78518 | 1.74078 |
| peak_rss_mib | 9.474 | 9.44587 |
| work_rss_mib | 9.3262 | 9.13904 |
