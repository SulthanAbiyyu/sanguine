---
schema: sanguine-bench/v1
case: sparse_kmeans_plusplus
module: cluster
features: cluster.kmeans_plusplus
workload: 50000 rows, 2000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 659
heap_bytes_per_run: 17461912
---

# sparse_kmeans_plusplus

50000 rows, 2000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 27 | 11.3078 | 10.3842 | 12.7376 | 63.746 | 561.051 | 344.828 | 182.521 | 194.953 | 80.75 |
| sklearn | 24 | 12.6149 | 10.4801 | 13.9333 | 135.032 | 1079.23 | 1547.4 | 405.959 | 256.859 | 6.03125 |
| sklearn_1t | 21 | 14.6354 | 14.4329 | 15.4688 | 6.30141 | 42.5823 | 218.979 | 44.9033 | 255.031 | 3.84375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.1156 | 1.29428 |
| cpu_ms | 2.11828 | 0.0988518 |
| minstructions | 4.48747 | 0.63504 |
| peak_rss_mib | 1.31754 | 1.30817 |
| work_rss_mib | 0.0746904 | 0.0476006 |
