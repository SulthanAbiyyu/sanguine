---
schema: sanguine-bench/v1
case: MiniBatchKMeans
module: cluster
features: cluster.MiniBatchKMeans
workload: 100000 rows, 20 columns, 8 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.16e-09
max_rel_error: 5.83e-16
heap_allocs_per_run: 2021
heap_bytes_per_run: 27038608
---

# MiniBatchKMeans

100000 rows, 20 columns, 8 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 56 | 5.42317 | 5.17254 | 5.59542 | 9.44847 | 174.323 | 126.407 | 33.2787 | 31.7969 | 10.3125 |
| sklearn | 6 | 55.0552 | 53.758 | 56.5524 | 601.146 | 1089.45 | 7938.01 | 1954.5 | 200.562 | 5.45312 |
| sklearn_1t | 8 | 40.7029 | 40.3269 | 41.2418 | 38.1383 | 93.7402 | 282.459 | 159.725 | 196.547 | 1.35938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.1519 | 7.50537 |
| cpu_ms | 63.6236 | 4.03645 |
| minstructions | 62.7973 | 2.23452 |
| peak_rss_mib | 6.30762 | 6.18133 |
| work_rss_mib | 0.528788 | 0.131818 |
