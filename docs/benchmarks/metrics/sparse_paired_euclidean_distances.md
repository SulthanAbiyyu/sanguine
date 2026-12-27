---
schema: sanguine-bench/v1
case: sparse_paired_euclidean_distances
module: metrics
features: metrics.pairwise.paired_euclidean_distances
workload: 100000 by 100000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 61
heap_bytes_per_run: 3200488
---

# sparse_paired_euclidean_distances

100000 by 100000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 21 | 13.7907 | 10.6747 | 17.0636 | 38.675 | 268.348 | 296.373 | 77.3375 | 482.641 | 2.76562 |
| sklearn | 5 | 91.2764 | 70.5422 | 112.6 | 41.5923 | 45.005 | 361.909 | 95.8381 | 734.719 | 0 |
| sklearn_1t | 5 | 104.092 | 87.6029 | 135.574 | 17.9875 | 16.414 | 389.376 | 57.6412 | 733.844 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.61869 | 7.54799 |
| cpu_ms | 1.07543 | 0.465093 |
| minstructions | 1.22113 | 1.3138 |
| peak_rss_mib | 1.52229 | 1.52048 |
| work_rss_mib | 0 | 0 |
