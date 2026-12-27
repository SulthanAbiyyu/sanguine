---
schema: sanguine-bench/v1
case: sparse_RandomizedSearchCV
module: model_selection
features: model_selection.RandomizedSearchCV
workload: 5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 2504
heap_bytes_per_run: 26342208
---

# sparse_RandomizedSearchCV

5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 21.0727 | 20.7281 | 22.883 | 21.1875 | 99.5887 | 694.715 | 83.6897 | 12.1562 | 2.29688 |
| sklearn | 8 | 39.9306 | 39.0756 | 40.3306 | 34.2171 | 86.049 | 752.112 | 136.105 | 141.719 | 1.01562 |
| sklearn_1t | 8 | 39.9827 | 39.7402 | 40.6148 | 34.3946 | 85.9446 | 753.354 | 137.745 | 141.812 | 1.01562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.8949 | 1.89737 |
| cpu_ms | 1.61497 | 1.62334 |
| minstructions | 1.08262 | 1.08441 |
| peak_rss_mib | 11.6581 | 11.6658 |
| work_rss_mib | 0.442177 | 0.442177 |
