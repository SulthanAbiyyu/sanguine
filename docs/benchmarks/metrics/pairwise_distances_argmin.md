---
schema: sanguine-bench/v1
case: pairwise_distances_argmin
module: metrics
features: metrics.pairwise_distances_argmin
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 66
heap_bytes_per_run: 810936
---

# pairwise_distances_argmin

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 909 | 0.324083 | 0.312791 | 0.364083 | 2.79701 | 846.932 | 37.2547 | 8.68544 | 3.375 | 1.1875 |
| sklearn | 101 | 3.06958 | 1.64392 | 3.80004 | 32.9858 | 1104.06 | 477.897 | 104.495 | 135.562 | 0.59375 |
| sklearn_1t | 68 | 4.34154 | 4.23354 | 5.39487 | 3.91517 | 88.5405 | 134.735 | 16.5481 | 135.203 | 0.171875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.4716 | 13.3964 |
| cpu_ms | 11.7933 | 1.39977 |
| minstructions | 12.8278 | 3.61659 |
| peak_rss_mib | 40.1667 | 40.0602 |
| work_rss_mib | 0.5 | 0.144737 |
