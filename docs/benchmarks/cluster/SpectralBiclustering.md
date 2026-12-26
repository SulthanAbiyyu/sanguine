---
schema: sanguine-bench/v1
case: SpectralBiclustering
module: cluster
features: cluster.SpectralBiclustering
workload: 1000 rows, 200 columns, 5 by 4 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 25446
heap_bytes_per_run: 98474012
---

# SpectralBiclustering

1000 rows, 200 columns, 5 by 4 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 17 | 18.4319 | 16.5985 | 23.6948 | 18.0857 | 96.0273 | 371.595 | 66.0517 | 14.8281 | 4.23438 |
| sklearn | 5 | 83.3075 | 81.1027 | 86 | 729.928 | 875.17 | 6383.8 | 2298.04 | 158.969 | 4.07812 |
| sklearn_1t | 9 | 35.8108 | 34.9906 | 36.5136 | 18.1773 | 50.831 | 547.964 | 101.678 | 156.172 | 0.828125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.51974 | 1.94287 |
| cpu_ms | 40.3595 | 1.00507 |
| minstructions | 17.1794 | 1.47463 |
| peak_rss_mib | 10.7208 | 10.5321 |
| work_rss_mib | 0.9631 | 0.195572 |
