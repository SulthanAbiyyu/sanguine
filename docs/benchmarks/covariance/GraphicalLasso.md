---
schema: sanguine-bench/v1
case: GraphicalLasso
module: covariance
features: covariance.GraphicalLasso
workload: 1000 rows, 100 columns in a chain, alpha 0.05, gap below 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.51e-11
max_rel_error: 3.51e-11
heap_allocs_per_run: 3066
heap_bytes_per_run: 4118312
---

# GraphicalLasso

1000 rows, 100 columns in a chain, alpha 0.05, gap below 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.313 | 12.1979 | 12.4722 | 12.33 | 99.9736 | 257.83 | 49.4854 | 8.70312 | 1.42188 |
| sklearn | 8 | 42.3109 | 41.7293 | 42.6099 | 38.1082 | 90.2539 | 654.049 | 133.928 | 138.234 | 0.46875 |
| sklearn_1t | 8 | 42.0141 | 41.381 | 42.5741 | 38.1968 | 90.8973 | 651.001 | 134.186 | 138.312 | 0.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.43629 | 3.41219 |
| cpu_ms | 3.09068 | 3.09786 |
| minstructions | 2.53675 | 2.52493 |
| peak_rss_mib | 15.8833 | 15.8923 |
| work_rss_mib | 0.32967 | 0.351648 |
