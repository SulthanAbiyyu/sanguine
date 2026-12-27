---
schema: sanguine-bench/v1
case: PoissonRegressor
module: linear_model
features: linear_model.PoissonRegressor
workload: 20000 rows, 20 columns, tolerance 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 8.46e-09
max_rel_error: 8.46e-09
heap_allocs_per_run: 333
heap_bytes_per_run: 1315384
---

# PoissonRegressor

20000 rows, 20 columns, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 294 | 1.00196 | 0.985167 | 1.13421 | 1.02529 | 100.306 | 28.5797 | 4.01634 | 11.1719 | 1.09375 |
| sklearn | 186 | 1.42506 | 1.34696 | 2.61621 | 18.2588 | 1128.77 | 246.319 | 58.5864 | 140.297 | 1.4375 |
| sklearn_1t | 193 | 1.54221 | 1.51958 | 1.63658 | 1.41997 | 91.0468 | 21.87 | 5.73427 | 139.219 | 0.46875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.42228 | 1.53919 |
| cpu_ms | 17.8084 | 1.38495 |
| minstructions | 8.61868 | 0.765229 |
| peak_rss_mib | 12.558 | 12.4615 |
| work_rss_mib | 1.31429 | 0.428571 |
