---
schema: sanguine-bench/v1
case: KNeighborsTransformer
module: neighbors
features: neighbors.KNeighborsTransformer
workload: 20000 rows, 3 columns, 5 neighbours
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5e-16
max_rel_error: 5e-16
heap_allocs_per_run: 5991
heap_bytes_per_run: 10237880
---

# KNeighborsTransformer

20000 rows, 3 columns, 5 neighbours

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 48 | 6.25492 | 5.95263 | 6.61738 | 31.3594 | 501.26 | 344.326 | 105.066 | 14.4219 | 7.75 |
| sklearn | 13 | 24.026 | 22.913 | 24.5712 | 17.852 | 74.7431 | 357.373 | 79.4023 | 148.25 | 2.20312 |
| sklearn_1t | 13 | 23.5183 | 22.7065 | 24.489 | 18.823 | 79.7383 | 347.581 | 81.4546 | 148.25 | 2.45312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.84113 | 3.75997 |
| cpu_ms | 0.56927 | 0.600234 |
| minstructions | 1.03789 | 1.00945 |
| peak_rss_mib | 10.2795 | 10.2795 |
| work_rss_mib | 0.284274 | 0.316532 |
