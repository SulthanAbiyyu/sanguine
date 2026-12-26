---
schema: sanguine-bench/v1
case: dbscan_function
module: cluster
features: cluster.dbscan
workload: 20000 rows, 3 columns, radius 0.4
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 9559
heap_bytes_per_run: 23418528
---

# dbscan_function

20000 rows, 3 columns, radius 0.4

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 33 | 9.15454 | 8.64679 | 10.0343 | 43.0509 | 468.041 | 423.7 | 146.251 | 38.3594 | 31.6719 |
| sklearn | 9 | 36.7527 | 36.2611 | 36.9517 | 30.9258 | 84.1724 | 642.452 | 132.92 | 154.969 | 5.25 |
| sklearn_1t | 9 | 36.6737 | 36.1153 | 36.9727 | 31.1518 | 85.141 | 656.512 | 131.993 | 154.906 | 5.09375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.0147 | 4.00607 |
| cpu_ms | 0.718354 | 0.723603 |
| minstructions | 1.51629 | 1.54947 |
| peak_rss_mib | 4.03992 | 4.03829 |
| work_rss_mib | 0.165762 | 0.160829 |
