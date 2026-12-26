---
schema: sanguine-bench/v1
case: SpectralCoclustering
module: cluster
features: cluster.SpectralCoclustering
workload: 2000 rows, 400 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3321
heap_bytes_per_run: 40256960
---

# SpectralCoclustering

2000 rows, 400 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 35 | 7.74246 | 6.90804 | 15.6343 | 9.77261 | 112.014 | 135.332 | 31.6179 | 35.0312 | 9.3125 |
| sklearn | 10 | 29.101 | 27.5091 | 40.1999 | 219.97 | 727.562 | 1829.68 | 712.702 | 170.594 | 2.14062 |
| sklearn_1t | 32 | 9.07829 | 8.33429 | 13.0478 | 5.95197 | 61.803 | 129.979 | 28.6682 | 172.031 | 2.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.75862 | 1.17253 |
| cpu_ms | 22.5089 | 0.609046 |
| minstructions | 13.52 | 0.960446 |
| peak_rss_mib | 4.86976 | 4.91079 |
| work_rss_mib | 0.229866 | 0.231544 |
