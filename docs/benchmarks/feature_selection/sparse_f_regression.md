---
schema: sanguine-bench/v1
case: sparse_f_regression
module: feature_selection
features: feature_selection.f_regression
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 3.46e-14
max_rel_error: 3.46e-14
heap_allocs_per_run: 64
heap_bytes_per_run: 1843456
---

# sparse_f_regression

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 107 | 2.70296 | 2.62717 | 3.20742 | 8.55762 | 303.897 | 108.908 | 29.305 | 118.359 | 4.1875 |
| sklearn | 29 | 10.5565 | 10.4516 | 10.7251 | 8.7028 | 82.2296 | 161.962 | 37.7111 | 251 | 0.375 |
| sklearn_1t | 28 | 10.571 | 10.4106 | 11.7519 | 8.63586 | 80.1035 | 155.955 | 37.4799 | 251.375 | 0.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.90555 | 3.91089 |
| cpu_ms | 1.01696 | 1.00914 |
| minstructions | 1.48715 | 1.43199 |
| peak_rss_mib | 2.12066 | 2.12383 |
| work_rss_mib | 0.0895522 | 0.164179 |
