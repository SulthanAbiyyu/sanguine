---
schema: sanguine-bench/v1
case: pairwise_distances_argmin_min
module: metrics
features: metrics.pairwise_distances_argmin_min
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.78e-15
max_rel_error: 5.42e-16
heap_allocs_per_run: 57
heap_bytes_per_run: 802488
---

# pairwise_distances_argmin_min

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 777 | 0.386583 | 0.31975 | 0.418542 | 3.39936 | 879.697 | 37.1647 | 10.7163 | 3.42188 | 1.21875 |
| sklearn | 231 | 1.30329 | 0.834416 | 1.63292 | 13.9535 | 1070.86 | 176.835 | 45.2078 | 138.219 | 3.03125 |
| sklearn_1t | 239 | 1.26537 | 1.22192 | 1.29713 | 1.12818 | 89.6089 | 22.0311 | 4.60551 | 135.172 | 0.078125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.37131 | 3.27323 |
| cpu_ms | 4.10475 | 0.331881 |
| minstructions | 4.75814 | 0.592796 |
| peak_rss_mib | 40.3927 | 39.5023 |
| work_rss_mib | 2.48718 | 0.0641026 |
