---
schema: sanguine-bench/v1
case: LassoCV
module: linear_model
features: linear_model.LassoCV
workload: 5000 rows, 50 columns, 5 splits, 100 penalties, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.12e-10
max_rel_error: 9.48e-11
heap_allocs_per_run: 3298
heap_bytes_per_run: 14259704
---

# LassoCV

5000 rows, 50 columns, 5 splits, 100 penalties, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 60 | 4.99029 | 4.95817 | 5.07008 | 4.98726 | 99.7156 | 98.1455 | 18.9322 | 10.4375 | 2.15625 |
| sklearn | 32 | 9.53177 | 9.34542 | 9.81875 | 8.00397 | 83.9213 | 142.92 | 30.6536 | 145.5 | 4.23438 |
| sklearn_1t | 32 | 9.59852 | 9.46621 | 10.112 | 8.08618 | 83.6765 | 143.015 | 31.1344 | 145.484 | 4.42188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.91006 | 1.92344 |
| cpu_ms | 1.60488 | 1.62137 |
| minstructions | 1.4562 | 1.45717 |
| peak_rss_mib | 13.9401 | 13.9386 |
| work_rss_mib | 1.96377 | 2.05072 |
