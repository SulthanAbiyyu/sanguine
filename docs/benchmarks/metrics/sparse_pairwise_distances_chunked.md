---
schema: sanguine-bench/v1
case: sparse_pairwise_distances_chunked
module: metrics
features: metrics.pairwise_distances_chunked
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.46e-11
max_rel_error: 2.7e-16
heap_allocs_per_run: 42
heap_bytes_per_run: 13010776
---

# sparse_pairwise_distances_chunked

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 81 | 3.64208 | 3.12808 | 4.9785 | 16.1453 | 432.622 | 163.157 | 40.7327 | 31.8438 | 17.4531 |
| sklearn | 29 | 10.4499 | 9.7985 | 11.7706 | 0 | 0 | 131 | 35.3207 | 177.891 | 30.4844 |
| sklearn_1t | 29 | 10.4893 | 9.66454 | 11.6956 | 0 | 0 | 130.134 | 39.737 | 178.797 | 31.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.86921 | 2.88001 |
| cpu_ms | 0 | 0 |
| minstructions | 0.802905 | 0.797596 |
| peak_rss_mib | 5.58636 | 5.61482 |
| work_rss_mib | 1.74664 | 1.78693 |
