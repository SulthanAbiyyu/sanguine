---
schema: sanguine-bench/v1
case: sparse_manhattan_distances
module: metrics
features: metrics.pairwise.manhattan_distances
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_manhattan_distances

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 179 | 1.63187 | 1.54958 | 1.88538 | 8.57361 | 510.844 | 105.918 | 27.4432 | 80.4688 | 66.125 |
| sklearn | 5 | 166.128 | 140.034 | 184.701 | 1610.23 | 972.76 | 8453.79 | 4040.9 | 208.891 | 61.75 |
| sklearn_1t | 5 | 820.657 | 818.28 | 850.716 | 924.693 | 111.594 | 6427.85 | 3303.16 | 208.641 | 61.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 101.802 | 502.892 |
| cpu_ms | 187.813 | 107.853 |
| minstructions | 79.8146 | 60.6872 |
| peak_rss_mib | 2.59592 | 2.59282 |
| work_rss_mib | 0.933837 | 0.932183 |
