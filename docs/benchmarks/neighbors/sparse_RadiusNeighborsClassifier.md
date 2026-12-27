---
schema: sanguine-bench/v1
case: sparse_RadiusNeighborsClassifier
module: neighbors
features: neighbors.RadiusNeighborsClassifier
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 11179
heap_bytes_per_run: 55969260
---

# sparse_RadiusNeighborsClassifier

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 19.9856 | 17.8111 | 23.9376 | 139.499 | 689.37 | 1374.66 | 343.164 | 46.5938 | 36.2344 |
| sklearn | 5 | 94.6735 | 91.4373 | 96.4325 | 33.9735 | 36.1132 | 1253.6 | 322.989 | 427.234 | 286.781 |
| sklearn_1t | 5 | 77.0113 | 76.6477 | 77.8521 | 0 | 0 | 1251.04 | 289.349 | 427.422 | 287.062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.73709 | 3.85334 |
| cpu_ms | 0.243539 | 0 |
| minstructions | 0.911936 | 0.910069 |
| peak_rss_mib | 9.16935 | 9.17337 |
| work_rss_mib | 7.91462 | 7.92238 |
