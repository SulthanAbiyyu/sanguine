---
schema: sanguine-bench/v1
case: sparse_LinearRegression
module: linear_model
features: linear_model.LinearRegression
workload: 10000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.16e-08
max_rel_error: 6.34e-09
heap_allocs_per_run: 244
heap_bytes_per_run: 7236344
---

# sparse_LinearRegression

10000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 20.8483 | 18.4359 | 27.7832 | 21.0811 | 98.1723 | 377.009 | 48.5291 | 22.7656 | 0.796875 |
| sklearn | 12 | 23.767 | 21.5882 | 38.0675 | 9.62938 | 37.9486 | 305.498 | 70.6895 | 157.469 | 0.953125 |
| sklearn_1t | 11 | 29.895 | 29.6112 | 30.3094 | 83.1878 | 277.92 | 320.107 | 135.365 | 156.594 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.14 | 1.43393 |
| cpu_ms | 0.456777 | 3.94608 |
| minstructions | 0.810319 | 0.84907 |
| peak_rss_mib | 6.91695 | 6.87852 |
| work_rss_mib | 1.19608 | 0 |
