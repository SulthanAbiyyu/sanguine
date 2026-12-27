---
schema: sanguine-bench/v1
case: ElasticNet
module: linear_model
features: linear_model.ElasticNet
workload: 20000 rows, 100 columns, tolerance 1e-10
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.91e-12
max_rel_error: 6.32e-12
heap_allocs_per_run: 38
heap_bytes_per_run: 991264
---

# ElasticNet

20000 rows, 100 columns, tolerance 1e-10

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 185 | 1.60858 | 1.53446 | 1.7285 | 1.62257 | 99.9638 | 23.1905 | 5.93946 | 23.0938 | 1.09375 |
| sklearn | 57 | 5.31562 | 5.15354 | 5.5305 | 4.672 | 87.6816 | 48.5832 | 19.4046 | 166.406 | 15.5156 |
| sklearn_1t | 56 | 5.37979 | 5.27163 | 5.56558 | 4.57433 | 84.6312 | 45.4458 | 19.0309 | 166.328 | 15.2188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.30454 | 3.34443 |
| cpu_ms | 2.87938 | 2.81919 |
| minstructions | 2.09496 | 1.95967 |
| peak_rss_mib | 7.20568 | 7.2023 |
| work_rss_mib | 14.1857 | 13.9143 |
