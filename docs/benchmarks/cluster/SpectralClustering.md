---
schema: sanguine-bench/v1
case: SpectralClustering
module: cluster
features: cluster.SpectralClustering
workload: 2000 rows, 3 columns, 5 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1678
heap_bytes_per_run: 75771240
---

# SpectralClustering

2000 rows, 3 columns, 5 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 22.9696 | 22.6591 | 23.5397 | 134.368 | 585.588 | 644.66 | 440.986 | 70.0625 | 63.6562 |
| sklearn | 5 | 101.757 | 100.542 | 109.642 | 949.975 | 911.942 | 11711.6 | 3029.34 | 282.531 | 132.547 |
| sklearn_1t | 5 | 100.595 | 100.107 | 101.847 | 107.083 | 106.342 | 1115.25 | 397.082 | 281.219 | 131.156 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.43009 | 4.37948 |
| cpu_ms | 7.06993 | 0.796938 |
| minstructions | 18.167 | 1.72999 |
| peak_rss_mib | 4.03256 | 4.01383 |
| work_rss_mib | 2.08223 | 2.06038 |
