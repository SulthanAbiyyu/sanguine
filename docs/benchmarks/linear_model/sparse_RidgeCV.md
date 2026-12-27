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
max_abs_error: 2.45e-13
max_rel_error: 1.99e-13
heap_allocs_per_run: 362
heap_bytes_per_run: 22182288
---

# sparse_RidgeCV

10000 rows, 300 columns, 20 values a row, 3 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 29 | 10.3853 | 10.329 | 10.8848 | 10.506 | 99.988 | 195.828 | 41.3704 | 17.375 | 3.03125 |
| sklearn | 8 | 40.8728 | 39.8218 | 42.0412 | 36.966 | 90.3948 | 496.396 | 152.349 | 172.859 | 24.7344 |
| sklearn_1t | 8 | 40.226 | 39.591 | 41.1302 | 35.7338 | 88.7709 | 473.839 | 147.928 | 172.469 | 24.3594 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.93563 | 3.87335 |
| cpu_ms | 3.51855 | 3.40126 |
| minstructions | 2.53485 | 2.41966 |
| peak_rss_mib | 9.94874 | 9.92626 |
| work_rss_mib | 8.15979 | 8.03608 |
