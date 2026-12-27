---
schema: sanguine-bench/v1
case: sparse_BisectingKMeans
module: cluster
features: cluster.BisectingKMeans
workload: 50000 rows, 2000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.73e-09
max_rel_error: 1.86e-16
heap_allocs_per_run: 2236
heap_bytes_per_run: 235850900
---

# sparse_BisectingKMeans

50000 rows, 2000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 78.2599 | 71.3994 | 81.837 | 434.003 | 563.11 | 6280.05 | 1340.79 | 129.344 | 15.1406 |
| sklearn | 5 | 174.609 | 157.044 | 185.779 | 1656.59 | 955.831 | 10660.7 | 4902.85 | 270.734 | 19.9844 |
| sklearn_1t | 5 | 250.266 | 248.494 | 256.633 | 279.909 | 110.999 | 3985.6 | 990.489 | 268.344 | 17.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.23114 | 3.19788 |
| cpu_ms | 3.81701 | 0.644946 |
| minstructions | 1.69756 | 0.634645 |
| peak_rss_mib | 2.09314 | 2.07466 |
| work_rss_mib | 1.31992 | 1.16409 |
