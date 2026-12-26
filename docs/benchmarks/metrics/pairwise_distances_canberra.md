---
schema: sanguine-bench/v1
case: pairwise_distances_canberra
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.24e-14
max_rel_error: 9.78e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_distances_canberra

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 294 | 1.00675 | 0.973 | 1.09163 | 8.98625 | 878.016 | 79.9964 | 29.3497 | 18.2031 | 16 |
| sklearn | 29 | 10.4614 | 10.1814 | 11.2524 | 9.25167 | 87.7584 | 198.061 | 39.2604 | 150.438 | 15.2656 |
| sklearn_1t | 30 | 10.2378 | 10.1916 | 11.0541 | 9.09984 | 88.0548 | 194.79 | 38.585 | 150.391 | 15.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.3913 | 10.1692 |
| cpu_ms | 1.02954 | 1.01264 |
| minstructions | 2.47588 | 2.43498 |
| peak_rss_mib | 8.26438 | 8.2618 |
| work_rss_mib | 0.954102 | 0.964844 |
