---
schema: sanguine-bench/v1
case: pairwise_distances_braycurtis
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 6.66e-16
max_rel_error: 5.1e-16
heap_allocs_per_run: 3
heap_bytes_per_run: 16161304
---

# pairwise_distances_braycurtis

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 85 | 3.54325 | 3.5295 | 3.61208 | 3.57052 | 100.297 | 72.0378 | 14.4051 | 25.2344 | 23.2344 |
| sklearn | 51 | 5.92625 | 5.90675 | 6.06562 | 3.8526 | 64.7003 | 139.495 | 17.6456 | 148.781 | 15 |
| sklearn_1t | 51 | 5.94088 | 5.90408 | 6.18363 | 4.5049 | 75.3473 | 139.774 | 19.6647 | 148.828 | 15.0312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.67255 | 1.67667 |
| cpu_ms | 1.079 | 1.26169 |
| minstructions | 1.93641 | 1.94029 |
| peak_rss_mib | 5.89598 | 5.89783 |
| work_rss_mib | 0.645595 | 0.64694 |
