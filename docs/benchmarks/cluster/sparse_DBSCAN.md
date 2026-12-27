---
schema: sanguine-bench/v1
case: sparse_dbscan
module: cluster
features: cluster.dbscan
workload: 10000 rows in 5 groups, 1000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 5083
heap_bytes_per_run: 84212272
---

# sparse_dbscan

10000 rows in 5 groups, 1000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 76.1508 | 64.2628 | 82.7334 | 601.243 | 823.289 | 7758.78 | 1793.11 | 56.2812 | 31.1875 |
| sklearn | 5 | 259.489 | 258.441 | 279.083 | 273.632 | 103.848 | 5175.84 | 1065.59 | 931.219 | 767.922 |
| sklearn_1t | 5 | 261.46 | 259.107 | 262.55 | 259.578 | 99.5382 | 5175.27 | 1054.85 | 931.234 | 767.953 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.40756 | 3.43346 |
| cpu_ms | 0.45511 | 0.431736 |
| minstructions | 0.667095 | 0.66702 |
| peak_rss_mib | 16.5458 | 16.5461 |
| work_rss_mib | 24.6227 | 24.6237 |
