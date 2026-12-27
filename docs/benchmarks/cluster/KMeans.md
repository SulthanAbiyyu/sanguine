---
schema: sanguine-bench/v1
case: KMeans
module: cluster
features: cluster.KMeans
workload: 100000 rows, 20 columns, 8 clusters
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 9.31e-10
max_rel_error: 4.66e-16
heap_allocs_per_run: 523
heap_bytes_per_run: 51324168
---

# KMeans

100000 rows, 20 columns, 8 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 37 | 8.00471 | 7.81554 | 8.72592 | 18.4031 | 226.254 | 252.565 | 64.5946 | 57.375 | 35.6094 |
| sklearn | 19 | 15.9065 | 15.2001 | 17.103 | 176.625 | 1107.64 | 1903.72 | 572.013 | 211.625 | 29.7344 |
| sklearn_1t | 16 | 19.6293 | 19.1827 | 19.9778 | 17.5987 | 89.6933 | 278.736 | 70.2584 | 195.75 | 13.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.98715 | 2.45222 |
| cpu_ms | 9.59761 | 0.956293 |
| minstructions | 7.53753 | 1.10362 |
| peak_rss_mib | 3.68845 | 3.41176 |
| work_rss_mib | 0.835015 | 0.384379 |
