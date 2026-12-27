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
max_abs_error: 4.26e-14
max_rel_error: 1.55e-14
heap_allocs_per_run: 25
heap_bytes_per_run: 444728
---

# sparse_SGDRegressor

10000 rows, 2000 columns, 40 values a row, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 30 | 9.58465 | 9.08033 | 12.8241 | 9.96142 | 98.2685 | 213.355 | 39.125 | 22.5781 | 0.5625 |
| sklearn | 27 | 11.3965 | 11.2144 | 11.4893 | 10.2059 | 89.8038 | 219.247 | 43.0914 | 158.375 | 0.03125 |
| sklearn_1t | 27 | 11.341 | 11.2543 | 11.5568 | 9.97196 | 87.682 | 212.234 | 41.8108 | 158.281 | 0.046875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.18904 | 1.18325 |
| cpu_ms | 1.02455 | 1.00106 |
| minstructions | 1.02761 | 0.994746 |
| peak_rss_mib | 7.01453 | 7.01038 |
| work_rss_mib | 0.0555556 | 0.0833333 |
