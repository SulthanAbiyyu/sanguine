---
schema: sanguine-bench/v1
case: sparse_SGDOneClassSVM
module: linear_model
features: linear_model.SGDOneClassSVM
workload: 20000 rows, 5000 columns, 50 values a row, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.33e-17
max_rel_error: 8.33e-17
heap_allocs_per_run: 26
heap_bytes_per_run: 1090824
---

# sparse_SGDOneClassSVM

20000 rows, 5000 columns, 50 values a row, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 19 | 14.9545 | 14.3715 | 20.0128 | 15.9701 | 100.197 | 339.158 | 61.7777 | 44.6875 | 0.359375 |
| sklearn | 20 | 15.6777 | 15.0169 | 16.4883 | 12.0201 | 76.937 | 226.548 | 53.1582 | 183.938 | 0 |
| sklearn_1t | 20 | 15.1063 | 14.6145 | 15.5779 | 12.063 | 79.9479 | 225.261 | 52.1702 | 183.984 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.04836 | 1.01015 |
| cpu_ms | 0.752663 | 0.755347 |
| minstructions | 0.667971 | 0.664178 |
| peak_rss_mib | 4.11608 | 4.11713 |
| work_rss_mib | 0 | 0.0869565 |
