---
schema: sanguine-bench/v1
case: sparse_KernelPCA
module: decomposition
features: decomposition.KernelPCA
workload: 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 4e-15
max_rel_error: 2.47e-15
heap_allocs_per_run: 4289
heap_bytes_per_run: 79746848
---

# sparse_KernelPCA

2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 63.2672 | 60.402 | 69.6881 | 417.693 | 655.562 | 1610.32 | 1253.73 | 54.1875 | 44.4844 |
| sklearn | 5 | 124.231 | 123.118 | 129.998 | 132.758 | 105.429 | 603.658 | 476.251 | 170.969 | 31.0625 |
| sklearn_1t | 5 | 123.309 | 122.146 | 135.856 | 110.404 | 86.6819 | 571.175 | 472.011 | 170.812 | 30.8906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.96359 | 1.94902 |
| cpu_ms | 0.317836 | 0.264319 |
| minstructions | 0.374868 | 0.354697 |
| peak_rss_mib | 3.15513 | 3.15225 |
| work_rss_mib | 0.698279 | 0.694415 |
