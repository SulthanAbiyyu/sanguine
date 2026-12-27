---
schema: sanguine-bench/v1
case: sparse_ElasticNet
module: linear_model
features: linear_model.ElasticNet
workload: 10000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 7.37e-08
max_rel_error: 4.53e-08
heap_allocs_per_run: 73
heap_bytes_per_run: 7290312
---

# sparse_ElasticNet

10000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 13 | 24.0806 | 23.9482 | 25.5218 | 24.3292 | 99.5289 | 681.587 | 96.2052 | 22.4531 | 0.453125 |
| sklearn | 7 | 46.1923 | 46.1157 | 46.557 | 41.1947 | 89.0308 | 722.589 | 171.483 | 158.25 | 1.8125 |
| sklearn_1t | 7 | 46.0265 | 45.9718 | 46.1196 | 42.0024 | 91.2235 | 729.969 | 172.255 | 158.391 | 2.04688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.91824 | 1.91135 |
| cpu_ms | 1.69322 | 1.72642 |
| minstructions | 1.06016 | 1.07099 |
| peak_rss_mib | 7.04802 | 7.05428 |
| work_rss_mib | 4 | 4.51724 |
