---
schema: sanguine-bench/v1
case: sparse_laplacian_kernel
module: metrics
features: metrics.pairwise.laplacian_kernel
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_laplacian_kernel

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 36 | 8.82381 | 5.82875 | 10.8973 | 36.8784 | 431.757 | 294.887 | 73.6477 | 86.7344 | 72.3594 |
| sklearn | 5 | 399.447 | 377.444 | 457.697 | 2127.19 | 520.113 | 7523.18 | 3766.93 | 209.172 | 58.75 |
| sklearn_1t | 5 | 2358.28 | 2288.18 | 3697.89 | 2180.68 | 82.5422 | 6691.26 | 3382.15 | 209.203 | 61.5469 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 45.2693 | 267.264 |
| cpu_ms | 57.6812 | 59.1317 |
| minstructions | 25.512 | 22.6909 |
| peak_rss_mib | 2.41164 | 2.412 |
| work_rss_mib | 0.81192 | 0.850572 |
