---
schema: sanguine-bench/v1
case: normalize
module: preprocessing
features: preprocessing.normalize
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 3200008
---

# normalize

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1246 | 0.240208 | 0.2325 | 0.248458 | 0.241097 | 100.18 | 9.00872 | 0.97293 | 15.625 | 6.4375 |
| sklearn | 879 | 0.3395 | 0.329542 | 0.352042 | 0.284997 | 83.521 | 6.64155 | 1.23546 | 143.984 | 6.10938 |
| sklearn_1t | 877 | 0.339792 | 0.329833 | 0.357042 | 0.294689 | 86.1428 | 6.78644 | 1.26865 | 144.109 | 6.09375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.41336 | 1.41457 |
| cpu_ms | 1.18208 | 1.22228 |
| minstructions | 0.737236 | 0.753319 |
| peak_rss_mib | 9.215 | 9.223 |
| work_rss_mib | 0.949029 | 0.946602 |
