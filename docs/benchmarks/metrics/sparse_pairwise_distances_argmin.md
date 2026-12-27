---
schema: sanguine-bench/v1
case: sparse_pairwise_distances_argmin
module: metrics
features: metrics.pairwise_distances_argmin
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 135
heap_bytes_per_run: 7429040
---

# sparse_pairwise_distances_argmin

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 135 | 2.20312 | 1.96271 | 2.43625 | 12.7962 | 573.385 | 139.258 | 32.8243 | 22.25 | 7.92188 |
| sklearn | 23 | 13.5556 | 13.2376 | 14.0113 | 9.99467 | 73.3446 | 148.926 | 38.1006 | 178.016 | 30.6875 |
| sklearn_1t | 22 | 13.6319 | 13.1432 | 14.137 | 4.48339 | 32.7777 | 148.099 | 40.2504 | 178.031 | 30.4844 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.15289 | 6.18751 |
| cpu_ms | 0.781066 | 0.350369 |
| minstructions | 1.06943 | 1.06349 |
| peak_rss_mib | 8.0007 | 8.0014 |
| work_rss_mib | 3.87377 | 3.84813 |
