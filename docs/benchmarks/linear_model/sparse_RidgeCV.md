---
schema: sanguine-bench/v1
case: sparse_RidgeCV
module: linear_model
features: linear_model.RidgeCV
workload: 10000 rows, 300 columns, 20 values a row, 3 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.42e-13
max_rel_error: 1.96e-13
heap_allocs_per_run: 362
heap_bytes_per_run: 22182288
---

# sparse_RidgeCV

10000 rows, 300 columns, 20 values a row, 3 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.7812 | 19.5737 | 21.4079 | 20.8536 | 100.479 | 248.523 | 48.637 | 17.2656 | 2.9375 |
| sklearn | 7 | 45.1193 | 44.6938 | 46.2845 | 14.4555 | 31.8807 | 471.311 | 142.833 | 171.016 | 24.25 |
| sklearn_1t | 8 | 41.7582 | 40.8413 | 43.2899 | 0 | 0 | 467.123 | 140.58 | 170.906 | 24.1406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.17116 | 2.00942 |
| cpu_ms | 0.693191 | 0 |
| minstructions | 1.89645 | 1.8796 |
| peak_rss_mib | 9.90498 | 9.89864 |
| work_rss_mib | 8.25532 | 8.21809 |
