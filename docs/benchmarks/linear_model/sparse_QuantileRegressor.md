---
schema: sanguine-bench/v1
case: sparse_QuantileRegressor
module: linear_model
features: linear_model.QuantileRegressor
workload: 500 rows, 50 columns, 10 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 5.44e-13
max_rel_error: 2.69e-13
heap_allocs_per_run: 1086
heap_bytes_per_run: 2364556
---

# sparse_QuantileRegressor

500 rows, 50 columns, 10 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 276 | 1.07554 | 1.05329 | 1.16712 | 1.08796 | 99.7497 | 27.0525 | 4.05319 | 7.9375 | 1.15625 |
| sklearn | 16 | 19.6649 | 19.5138 | 20.0668 | 18.4848 | 93.8998 | 321.229 | 78.016 | 141.203 | 4.85938 |
| sklearn_1t | 15 | 19.8447 | 19.6002 | 26.76 | 18.881 | 89.0845 | 319.988 | 78.593 | 141.297 | 5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 18.2837 | 18.4509 |
| cpu_ms | 16.9903 | 17.3545 |
| minstructions | 11.8743 | 11.8284 |
| peak_rss_mib | 17.7894 | 17.8012 |
| work_rss_mib | 4.2027 | 4.32432 |
