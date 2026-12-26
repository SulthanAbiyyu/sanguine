---
schema: sanguine-bench/v1
case: DBSCAN
module: cluster
features: cluster.DBSCAN
workload: 20000 rows, 3 columns, radius 0.4
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 9558
heap_bytes_per_run: 23418008
---

# DBSCAN

20000 rows, 3 columns, radius 0.4

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 34 | 8.75248 | 8.54296 | 9.43604 | 42.6365 | 481.525 | 423.332 | 144.744 | 38.4375 | 31.7812 |
| sklearn | 9 | 36.1661 | 35.813 | 36.7598 | 29.7138 | 81.9974 | 644.927 | 128.058 | 155.016 | 5.0625 |
| sklearn_1t | 9 | 36.2422 | 35.9072 | 36.6914 | 29.9871 | 82.7279 | 650.382 | 130.304 | 154.844 | 5.07812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.1321 | 4.14079 |
| cpu_ms | 0.69691 | 0.70332 |
| minstructions | 1.52345 | 1.53634 |
| peak_rss_mib | 4.03293 | 4.02846 |
| work_rss_mib | 0.159292 | 0.159784 |
