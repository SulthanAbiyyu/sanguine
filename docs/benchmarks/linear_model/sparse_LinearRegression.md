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
| sanguine | 29 | 10.6285 | 10.5215 | 10.7075 | 10.6234 | 99.9522 | 327.744 | 42.8969 | 22.5 | 0.46875 |
| sklearn | 20 | 15.3503 | 15.1728 | 15.4666 | 13.949 | 90.8806 | 307.269 | 56.9468 | 158.906 | 0.78125 |
| sklearn_1t | 20 | 15.374 | 15.2569 | 15.566 | 13.6265 | 88.6079 | 306.663 | 55.6946 | 158.938 | 0.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.44426 | 1.44649 |
| cpu_ms | 1.31304 | 1.28269 |
| minstructions | 0.93753 | 0.93568 |
| peak_rss_mib | 7.0625 | 7.06389 |
| work_rss_mib | 1.66667 | 1.6 |
