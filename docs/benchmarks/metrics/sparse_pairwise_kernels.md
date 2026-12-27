---
schema: sanguine-bench/v1
case: sparse_pairwise_kernels
module: metrics
features: metrics.pairwise.pairwise_kernels
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.5e-46
max_rel_error: 3.5e-46
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_pairwise_kernels

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 74 | 4.013 | 3.71558 | 4.67954 | 27.1115 | 664.268 | 320.658 | 69.1562 | 79.7344 | 65.3594 |
| sklearn | 17 | 17.5586 | 17.2316 | 19.7559 | 7.16889 | 40.5677 | 327.692 | 55.8805 | 208.5 | 61.1719 |
| sklearn_1t | 17 | 17.428 | 16.5303 | 27.6345 | 0 | 0 | 323.009 | 55.789 | 209.609 | 61.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.37544 | 4.34288 |
| cpu_ms | 0.264422 | 0 |
| minstructions | 1.02194 | 1.00733 |
| peak_rss_mib | 2.61493 | 2.62885 |
| work_rss_mib | 0.935931 | 0.939039 |
