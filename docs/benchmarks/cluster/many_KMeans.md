---
schema: sanguine-bench/v1
case: many_KMeans
module: cluster
features: cluster.KMeans
workload: 50000 rows, 20 columns, 100 clusters, against algorithm elkan
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.66e-10
max_rel_error: 5.01e-16
heap_allocs_per_run: 4608
heap_bytes_per_run: 1683410840
---

# many_KMeans

50000 rows, 20 columns, 100 clusters, against algorithm elkan

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 138.252 | 129.791 | 168.091 | 356.052 | 243.789 | 3287.06 | 1200.83 | 76.7656 | 62.5781 |
| sklearn | 5 | 153.833 | 150.91 | 158.701 | 1341.7 | 872.799 | 12847.8 | 4217.09 | 212.234 | 50.9531 |
| sklearn_1t | 5 | 243.519 | 240.65 | 246.176 | 233.488 | 95.8158 | 4325.23 | 941.751 | 205.094 | 43.8906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.11269 | 1.7614 |
| cpu_ms | 3.76827 | 0.655769 |
| minstructions | 3.9086 | 1.31583 |
| peak_rss_mib | 2.76471 | 2.67169 |
| work_rss_mib | 0.814232 | 0.701373 |
