---
schema: sanguine-bench/v1
case: sparse_pairwise_distances_argmin_min
module: metrics
features: metrics.pairwise_distances_argmin_min
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 115
heap_bytes_per_run: 7076120
---

# sparse_pairwise_distances_argmin_min

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 107 | 2.81146 | 2.40654 | 3.18558 | 15.151 | 537.486 | 143.753 | 34.285 | 22.2812 | 7.90625 |
| sklearn | 6 | 55.5004 | 30.5642 | 124.302 | 67.3411 | 105.061 | 164.573 | 108.25 | 181.828 | 34.25 |
| sklearn_1t | 13 | 23.3443 | 22.5081 | 24.3648 | 37.2439 | 159.601 | 150.374 | 50.1084 | 181.562 | 33.8438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 19.7408 | 8.30327 |
| cpu_ms | 4.44466 | 2.45818 |
| minstructions | 1.14484 | 1.04606 |
| peak_rss_mib | 8.16059 | 8.14867 |
| work_rss_mib | 4.33202 | 4.28063 |
