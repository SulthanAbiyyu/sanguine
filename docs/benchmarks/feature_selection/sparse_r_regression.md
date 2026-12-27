---
schema: sanguine-bench/v1
case: sparse_r_regression
module: feature_selection
features: feature_selection.r_regression
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 6.94e-18
max_rel_error: 6.94e-18
heap_allocs_per_run: 38
heap_bytes_per_run: 1461120
---

# sparse_r_regression

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 174 | 1.66444 | 1.57258 | 2.02663 | 7.30801 | 421.725 | 85.801 | 24.56 | 118.141 | 4.01562 |
| sklearn | 30 | 10.0049 | 9.91058 | 10.1714 | 8.23187 | 81.8453 | 145.69 | 35.0002 | 250.953 | 0.28125 |
| sklearn_1t | 30 | 9.96177 | 9.82504 | 10.3798 | 9.10855 | 90.8155 | 147.409 | 37.0349 | 250.938 | 0.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.01098 | 5.98507 |
| cpu_ms | 1.12642 | 1.24638 |
| minstructions | 1.698 | 1.71804 |
| peak_rss_mib | 2.12419 | 2.12406 |
| work_rss_mib | 0.0700389 | 0.0700389 |
