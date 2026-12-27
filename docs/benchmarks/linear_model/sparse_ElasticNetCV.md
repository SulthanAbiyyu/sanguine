---
schema: sanguine-bench/v1
case: sparse_ElasticNetCV
module: linear_model
features: linear_model.ElasticNetCV
workload: 3000 rows, 1000 columns, 30 values a row, 5 splits, 20 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 2.4e-06
max_rel_error: 1.86e-06
heap_allocs_per_run: 1069
heap_bytes_per_run: 21543616
---

# sparse_ElasticNetCV

3000 rows, 1000 columns, 30 values a row, 5 splits, 20 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 164.465 | 163.111 | 169.71 | 164.649 | 99.7488 | 4996.37 | 660.934 | 11.9531 | 2.45312 |
| sklearn | 5 | 312.956 | 312.509 | 313.133 | 302.454 | 96.6561 | 4968.44 | 1229.99 | 140.234 | 0.6875 |
| sklearn_1t | 5 | 312.741 | 312.493 | 315.675 | 302.375 | 96.5144 | 4967.25 | 1229.11 | 140.234 | 0.640625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.90288 | 1.90157 |
| cpu_ms | 1.83696 | 1.83648 |
| minstructions | 0.994409 | 0.994173 |
| peak_rss_mib | 11.732 | 11.732 |
| work_rss_mib | 0.280255 | 0.261146 |
