---
schema: sanguine-bench/v1
case: sparse_SGDRegressor
module: linear_model
features: linear_model.SGDRegressor
workload: 10000 rows, 2000 columns, 40 values a row, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 4.62e-14
max_rel_error: 1.73e-14
heap_allocs_per_run: 25
heap_bytes_per_run: 444728
---

# sparse_SGDRegressor

10000 rows, 2000 columns, 40 values a row, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 29 | 10.5693 | 10.0103 | 11.1875 | 10.5098 | 99.8053 | 225.223 | 36.08 | 22.4219 | 0.421875 |
| sklearn | 25 | 12.1598 | 12.0774 | 13.1026 | 10.5385 | 86.0179 | 211.883 | 42.1158 | 156.438 | 0 |
| sklearn_1t | 25 | 12.2122 | 11.7937 | 12.2829 | 9.02615 | 74.6359 | 214.94 | 41.2595 | 156.312 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.15048 | 1.15545 |
| cpu_ms | 1.00272 | 0.858829 |
| minstructions | 0.940767 | 0.954342 |
| peak_rss_mib | 6.977 | 6.97143 |
| work_rss_mib | 0 | 0 |
