---
schema: sanguine-bench/v1
case: sparse_NearestNeighbors
module: neighbors
features: neighbors.NearestNeighbors
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 7.11e-15
max_rel_error: 2.85e-16
heap_allocs_per_run: 3035
heap_bytes_per_run: 45646064
---

# sparse_NearestNeighbors

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 17 | 17.9021 | 15.2433 | 25.2456 | 152.903 | 831.765 | 1565.5 | 351.637 | 21.6719 | 11.2969 |
| sklearn | 5 | 343.542 | 338.224 | 346.845 | 306.656 | 89.3782 | 1585 | 1039.1 | 690.031 | 549.172 |
| sklearn_1t | 5 | 408.35 | 402.849 | 431.498 | 340.589 | 82.6264 | 1570.52 | 1019.77 | 689.906 | 548.344 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 19.19 | 22.8102 |
| cpu_ms | 2.00556 | 2.22749 |
| minstructions | 1.01245 | 1.0032 |
| peak_rss_mib | 31.8399 | 31.8342 |
| work_rss_mib | 48.6127 | 48.5394 |
