---
schema: sanguine-bench/v1
case: pairwise_distances_chunked
module: metrics
features: metrics.pairwise_distances_chunked
workload: Row sums of 1000 by 1000 distances, 100 rows at a time
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.82e-12
max_rel_error: 3.23e-16
heap_allocs_per_run: 11
heap_bytes_per_run: 977744
---

# pairwise_distances_chunked

Row sums of 1000 by 1000 distances, 100 rows at a time

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 167 | 1.82425 | 1.64704 | 1.89604 | 3.71806 | 205.928 | 42.9365 | 13.0979 | 3.70312 | 1.51562 |
| sklearn | 123 | 2.42696 | 2.40062 | 2.51696 | 2.16094 | 88.5035 | 38.1499 | 8.85457 | 135.109 | 0 |
| sklearn_1t | 123 | 2.44379 | 2.39133 | 2.54929 | 1.99231 | 81.3419 | 36.9811 | 8.50088 | 135.172 | 0.046875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.33039 | 1.33961 |
| cpu_ms | 0.581202 | 0.535846 |
| minstructions | 0.888519 | 0.861296 |
| peak_rss_mib | 36.4852 | 36.5021 |
| work_rss_mib | 0 | 0.0309278 |
