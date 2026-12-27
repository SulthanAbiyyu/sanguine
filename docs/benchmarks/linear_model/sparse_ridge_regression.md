---
schema: sanguine-bench/v1
case: sparse_ridge_regression
module: linear_model
features: linear_model.ridge_regression
workload: 20000 rows, 300 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.52e-10
max_rel_error: 2.52e-10
heap_allocs_per_run: 75
heap_bytes_per_run: 9492192
---

# sparse_ridge_regression

20000 rows, 300 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 82 | 3.60931 | 3.59579 | 4.12746 | 3.66418 | 99.4569 | 71.2504 | 14.4339 | 23.9844 | 1.96875 |
| sklearn | 42 | 7.16069 | 7.12063 | 7.21246 | 5.6484 | 78.8752 | 162.297 | 24.4619 | 160.188 | 1.6875 |
| sklearn_1t | 42 | 7.21379 | 7.14021 | 7.25883 | 5.58688 | 77.5421 | 161.887 | 24.3631 | 160.141 | 1.48438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.98395 | 1.99866 |
| cpu_ms | 1.54152 | 1.52473 |
| minstructions | 2.27784 | 2.27208 |
| peak_rss_mib | 6.67883 | 6.67687 |
| work_rss_mib | 0.857143 | 0.753968 |
