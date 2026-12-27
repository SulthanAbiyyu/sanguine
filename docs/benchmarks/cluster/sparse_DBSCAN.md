---
schema: sanguine-bench/v1
case: sparse_DBSCAN
module: cluster
features: cluster.DBSCAN
workload: 10000 rows in 5 groups, 1000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 5083
heap_bytes_per_run: 84212272
---

# sparse_DBSCAN

10000 rows in 5 groups, 1000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 133.763 | 113.451 | 162.178 | 960.676 | 689.67 | 7759.83 | 1993.91 | 56.9531 | 31.9375 |
| sklearn | 5 | 446.632 | 423.095 | 475.269 | 527.809 | 117.987 | 5176.05 | 1299.73 | 931.406 | 767.828 |
| sklearn_1t | 5 | 263.689 | 262.711 | 266.69 | 197.844 | 74.9491 | 5143.79 | 1031.87 | 931.266 | 767.547 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.33899 | 1.97132 |
| cpu_ms | 0.549415 | 0.205943 |
| minstructions | 0.667032 | 0.662875 |
| peak_rss_mib | 16.3539 | 16.3514 |
| work_rss_mib | 24.0416 | 24.0328 |
