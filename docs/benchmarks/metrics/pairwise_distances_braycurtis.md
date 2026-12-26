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
heap_allocs_per_run: 35
heap_bytes_per_run: 9217560
---

# pairwise_distances_braycurtis

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 398 | 0.745146 | 0.647791 | 0.897791 | 6.16642 | 817.283 | 72.5693 | 19.4965 | 18.875 | 16.6875 |
| sklearn | 49 | 5.99317 | 5.91254 | 6.95171 | 8.84422 | 144.33 | 142.686 | 30.8788 | 151.547 | 16.0781 |
| sklearn_1t | 50 | 5.93681 | 5.90121 | 6.31313 | 6.50394 | 108.25 | 144.43 | 26.2373 | 150.109 | 14.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.04295 | 7.96732 |
| cpu_ms | 1.43426 | 1.05474 |
| minstructions | 1.9662 | 1.99024 |
| peak_rss_mib | 8.02897 | 7.95281 |
| work_rss_mib | 0.963483 | 0.895131 |
