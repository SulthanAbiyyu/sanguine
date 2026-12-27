---
schema: sanguine-bench/v1
case: sparse_paired_cosine_distances
module: metrics
features: metrics.pairwise.paired_cosine_distances
workload: 100000 by 100000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.55e-15
max_rel_error: 1.55e-15
heap_allocs_per_run: 52
heap_bytes_per_run: 2800928
---

# sparse_paired_cosine_distances

100000 by 100000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 33 | 9.00217 | 8.099 | 11.8006 | 32.9509 | 360.292 | 288.309 | 69.7634 | 482.609 | 3.84375 |
| sklearn | 5 | 72.0386 | 70.6173 | 73.3809 | 158.156 | 219.051 | 563.753 | 137.878 | 752.312 | 19.7969 |
| sklearn_1t | 6 | 50.4432 | 47.8777 | 54.2275 | 0 | 0 | 535.858 | 122.694 | 751.984 | 19.5781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.00236 | 5.60345 |
| cpu_ms | 4.79975 | 0 |
| minstructions | 1.95538 | 1.85863 |
| peak_rss_mib | 1.55884 | 1.55816 |
| work_rss_mib | 5.15041 | 5.0935 |
