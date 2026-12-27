---
schema: sanguine-bench/v1
case: sparse_MiniBatchKMeans
module: cluster
features: cluster.MiniBatchKMeans
workload: 50000 rows, 2000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 7.45e-09
max_rel_error: 3.72e-16
heap_allocs_per_run: 3492
heap_bytes_per_run: 117622404
---

# sparse_MiniBatchKMeans

50000 rows, 2000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 20.3701 | 19.9053 | 36.0136 | 28.8926 | 129.214 | 430.658 | 106.48 | 128.781 | 14.6094 |
| sklearn | 5 | 102.041 | 100.86 | 103.555 | 1030.01 | 1008.65 | 11342.4 | 3364.71 | 259.922 | 9.01562 |
| sklearn_1t | 5 | 60.6615 | 59.8054 | 60.8396 | 53.8593 | 89.0771 | 726.098 | 224.72 | 257.406 | 6.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.00935 | 2.97797 |
| cpu_ms | 35.6497 | 1.86412 |
| minstructions | 26.3374 | 1.68602 |
| peak_rss_mib | 2.01832 | 1.99879 |
| work_rss_mib | 0.617112 | 0.462032 |
