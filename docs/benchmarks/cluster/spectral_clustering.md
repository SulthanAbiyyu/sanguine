---
schema: sanguine-bench/v1
case: spectral_clustering
module: cluster
features: cluster.spectral_clustering
workload: A full graph of 2000 rows, 5 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 699
heap_bytes_per_run: 37280440
---

# spectral_clustering

A full graph of 2000 rows, 5 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 21.6732 | 20.4842 | 23.02 | 122.99 | 569.441 | 475.334 | 406.849 | 69.7031 | 32.0156 |
| sklearn | 5 | 79.7432 | 79.5274 | 80.3437 | 59.6717 | 74.701 | 738.036 | 245.644 | 280.172 | 99.5156 |
| sklearn_1t | 5 | 78.986 | 78.8774 | 80.4507 | 57.9188 | 72.9136 | 726.212 | 240.364 | 279.891 | 99.5781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.67935 | 3.64441 |
| cpu_ms | 0.485175 | 0.470923 |
| minstructions | 1.55267 | 1.52779 |
| peak_rss_mib | 4.0195 | 4.01547 |
| work_rss_mib | 3.10835 | 3.1103 |
