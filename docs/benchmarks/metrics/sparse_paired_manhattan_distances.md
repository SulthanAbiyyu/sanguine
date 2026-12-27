---
schema: sanguine-bench/v1
case: sparse_paired_manhattan_distances
module: metrics
features: metrics.pairwise.paired_manhattan_distances
workload: 100000 by 100000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 36
heap_bytes_per_run: 2200288
---

# sparse_paired_manhattan_distances

100000 by 100000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 40 | 7.43285 | 6.93246 | 8.76467 | 29.0063 | 379.612 | 296.015 | 71.2453 | 481.812 | 2.20312 |
| sklearn | 8 | 42.2695 | 41.9701 | 42.6288 | 0 | 0 | 393.547 | 54.2389 | 732.891 | 0 |
| sklearn_1t | 6 | 54.663 | 51.0621 | 57.6113 | 0 | 0 | 393.178 | 26.46 | 732.953 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.68685 | 7.35425 |
| cpu_ms | 0 | 0 |
| minstructions | 1.32948 | 1.32824 |
| peak_rss_mib | 1.52111 | 1.52124 |
| work_rss_mib | 0 | 0 |
