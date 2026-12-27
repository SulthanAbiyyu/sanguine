---
schema: sanguine-bench/v1
case: Lasso
module: linear_model
features: linear_model.Lasso
workload: 20000 rows, 100 columns, tolerance 1e-10
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.87e-13
max_rel_error: 2.87e-13
heap_allocs_per_run: 38
heap_bytes_per_run: 991264
---

# Lasso

20000 rows, 100 columns, tolerance 1e-10

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 186 | 1.57756 | 1.53679 | 1.78654 | 1.61896 | 99.9362 | 23.2222 | 5.97708 | 23.1094 | 1.10938 |
| sklearn | 54 | 5.57567 | 5.44738 | 5.73554 | 4.9404 | 88.3197 | 48.1167 | 20.5603 | 166.375 | 15.375 |
| sklearn_1t | 54 | 5.55398 | 5.48021 | 5.7285 | 5.42335 | 97.1695 | 47.7803 | 21.6099 | 166.703 | 15.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.53436 | 3.52061 |
| cpu_ms | 3.05158 | 3.34989 |
| minstructions | 2.07201 | 2.05752 |
| peak_rss_mib | 7.19946 | 7.21366 |
| work_rss_mib | 13.8592 | 14.1408 |
