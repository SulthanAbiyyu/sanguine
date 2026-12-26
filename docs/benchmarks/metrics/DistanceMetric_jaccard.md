---
schema: sanguine-bench/v1
case: DistanceMetric_jaccard
module: metrics
features: metrics.DistanceMetric
workload: 1000 x 1000 rows, 100 columns of zeros and ones
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3
heap_bytes_per_run: 8032024
---

# DistanceMetric_jaccard

1000 x 1000 rows, 100 columns of zeros and ones

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 284 | 1.0415 | 1.00996 | 1.15987 | 5.69469 | 537.383 | 107.709 | 18.9719 | 23.7031 | 15.8906 |
| sklearn | 26 | 11.568 | 11.3832 | 13.335 | 9.0233 | 76.1806 | 240.945 | 37.8341 | 168.297 | 13.1875 |
| sklearn_1t | 27 | 11.488 | 11.0025 | 11.9567 | 5.69879 | 49.6839 | 241.821 | 25.8436 | 167.234 | 13.4688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.107 | 11.0303 |
| cpu_ms | 1.58451 | 1.00072 |
| minstructions | 2.237 | 2.24514 |
| peak_rss_mib | 7.1002 | 7.05537 |
| work_rss_mib | 0.829892 | 0.847591 |
