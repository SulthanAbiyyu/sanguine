---
schema: sanguine-bench/v1
case: QuantileRegressor
module: linear_model
features: linear_model.QuantileRegressor
workload: 2000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.22e-15
max_rel_error: 1.55e-15
heap_allocs_per_run: 862
heap_bytes_per_run: 4151016
---

# QuantileRegressor

2000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 198 | 1.50852 | 1.48008 | 1.56888 | 1.51226 | 99.7169 | 26.882 | 5.74242 | 7.1875 | 0.75 |
| sklearn | 5 | 106.766 | 106.127 | 106.906 | 101.048 | 94.7593 | 1952.79 | 421.363 | 162.875 | 21.2188 |
| sklearn_1t | 5 | 107.01 | 106.21 | 123.187 | 101.762 | 92.2243 | 1941.37 | 414.68 | 162.734 | 21.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 70.7751 | 70.9369 |
| cpu_ms | 66.8196 | 67.2915 |
| minstructions | 72.6433 | 72.2184 |
| peak_rss_mib | 22.6609 | 22.6413 |
| work_rss_mib | 28.2917 | 28.0833 |
