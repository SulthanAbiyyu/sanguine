---
schema: sanguine-bench/v1
case: haversine_distances
module: metrics
features: metrics.pairwise.haversine_distances
workload: 1000 by 1000 positions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-15
max_rel_error: 8.75e-16
heap_allocs_per_run: 8
heap_bytes_per_run: 8052096
---

# haversine_distances

1000 by 1000 positions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 263 | 1.13571 | 1.11079 | 1.178 | 9.57377 | 838.165 | 100.591 | 31.37 | 17.875 | 15.9844 |
| sklearn | 14 | 21.7896 | 21.6537 | 22.5089 | 16.1527 | 73.9673 | 304.491 | 72.2273 | 150.078 | 14.625 |
| sklearn_1t | 14 | 21.8517 | 21.7881 | 22.338 | 16.7311 | 76.4122 | 302.033 | 73.6925 | 150.125 | 14.6562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 19.186 | 19.2406 |
| cpu_ms | 1.68719 | 1.74759 |
| minstructions | 3.02703 | 3.00259 |
| peak_rss_mib | 8.39598 | 8.3986 |
| work_rss_mib | 0.914956 | 0.916911 |
