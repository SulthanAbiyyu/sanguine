---
schema: sanguine-bench/v1
case: sparse_MultiTaskElasticNet
module: linear_model
features: linear_model.MultiTaskElasticNet
workload: 3000 rows, 1000 columns, 30 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 2.11e-07
max_rel_error: 1.61e-07
heap_allocs_per_run: 121
heap_bytes_per_run: 2081920
---

# sparse_MultiTaskElasticNet

3000 rows, 1000 columns, 30 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 20 | 14.8166 | 14.7309 | 16.8795 | 15.0315 | 99.4945 | 458.867 | 59.557 | 10.2812 | 0.75 |
| sklearn | 14 | 21.8309 | 21.6834 | 22.0136 | 18.9091 | 86.5278 | 407.552 | 79.0603 | 140.031 | 0.703125 |
| sklearn_1t | 14 | 21.8369 | 21.6921 | 21.9667 | 19.5176 | 89.4664 | 419.136 | 82.0351 | 139.781 | 0.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.47341 | 1.47381 |
| cpu_ms | 1.25796 | 1.29845 |
| minstructions | 0.888169 | 0.913415 |
| peak_rss_mib | 13.6201 | 13.5957 |
| work_rss_mib | 0.9375 | 0.5 |
