---
schema: sanguine-bench/v1
case: sparse_polynomial_kernel
module: metrics
features: metrics.pairwise.polynomial_kernel
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_polynomial_kernel

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 108 | 2.75554 | 2.37712 | 3.27787 | 13.4257 | 481.455 | 107.495 | 32.5034 | 80.4219 | 66.0625 |
| sklearn | 9 | 36.2318 | 35.6463 | 37.7602 | 46.5405 | 128.33 | 389.905 | 111.028 | 208.641 | 61.3594 |
| sklearn_1t | 6 | 54.8886 | 50.6089 | 57.7016 | 96.3067 | 177.437 | 393.643 | 152.885 | 211.328 | 63.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.1487 | 19.9194 |
| cpu_ms | 3.46653 | 7.17333 |
| minstructions | 3.62717 | 3.66195 |
| peak_rss_mib | 2.59433 | 2.62774 |
| work_rss_mib | 0.928808 | 0.965941 |
