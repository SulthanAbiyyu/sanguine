---
schema: sanguine-bench/v1
case: kmeans_plusplus
module: cluster
features: cluster.kmeans_plusplus
workload: 100000 rows, 20 columns, 20 centres
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 990
heap_bytes_per_run: 55718184
---

# kmeans_plusplus

100000 rows, 20 columns, 20 centres

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.2831 | 11.9633 | 12.4865 | 23.4286 | 190.08 | 308.596 | 83.6241 | 37.5781 | 16.0781 |
| sklearn | 14 | 22.4625 | 21.6187 | 24.8121 | 246.731 | 1088.8 | 2256.75 | 801.387 | 224.375 | 29.6562 |
| sklearn_1t | 12 | 25.2808 | 25.0187 | 26.0194 | 18.2893 | 71.919 | 291.203 | 81.5232 | 207.172 | 12.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.82874 | 2.05818 |
| cpu_ms | 10.5312 | 0.78064 |
| minstructions | 7.31295 | 0.943638 |
| peak_rss_mib | 5.97089 | 5.5131 |
| work_rss_mib | 1.84451 | 0.769679 |
