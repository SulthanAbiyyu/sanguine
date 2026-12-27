---
schema: sanguine-bench/v1
case: sparse_HDBSCAN
module: cluster
features: cluster.HDBSCAN
workload: 4000 rows in 5 groups, 1000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 11848
heap_bytes_per_run: 196429985
---

# sparse_HDBSCAN

4000 rows in 5 groups, 1000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 54.2793 | 53.9637 | 54.7444 | 133.124 | 245.047 | 2301.28 | 445.07 | 40.9375 | 26.5625 |
| sklearn | 5 | 174.763 | 173.804 | 185.742 | 166.169 | 93.9077 | 1976.56 | 681.634 | 393.672 | 246.891 |
| sklearn_1t | 5 | 176.477 | 176.165 | 188.062 | 166.648 | 92.9362 | 2008.53 | 692.005 | 393.578 | 246.703 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.2197 | 3.25127 |
| cpu_ms | 1.24823 | 1.25183 |
| minstructions | 0.858898 | 0.872789 |
| peak_rss_mib | 9.61641 | 9.61412 |
| work_rss_mib | 9.29471 | 9.28765 |
