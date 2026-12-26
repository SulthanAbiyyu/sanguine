---
schema: sanguine-bench/v1
case: HDBSCAN
module: cluster
features: cluster.HDBSCAN
workload: 10000 rows, 5 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 12719
heap_bytes_per_run: 21430393
---

# HDBSCAN

10000 rows, 5 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 61.1512 | 60.7 | 61.497 | 91.8148 | 150.347 | 1754.45 | 343.807 | 13.1562 | 6.40625 |
| sklearn | 5 | 186.526 | 185.908 | 188.293 | 175.018 | 93.5656 | 4486.06 | 722.97 | 151.891 | 1.67188 |
| sklearn_1t | 5 | 186.715 | 186.006 | 187.851 | 175.476 | 93.8374 | 4485.89 | 724.428 | 151.719 | 1.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.05024 | 3.05334 |
| cpu_ms | 1.90621 | 1.9112 |
| minstructions | 2.55697 | 2.55687 |
| peak_rss_mib | 11.5451 | 11.5321 |
| work_rss_mib | 0.260976 | 0.273171 |
