---
schema: sanguine-bench/v1
case: TweedieRegressor
module: linear_model
features: linear_model.TweedieRegressor
workload: 20000 rows, 20 columns, tolerance 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.72e-09
max_rel_error: 3.72e-09
heap_allocs_per_run: 369
heap_bytes_per_run: 1320576
---

# TweedieRegressor

20000 rows, 20 columns, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 253 | 1.16496 | 1.14625 | 1.34246 | 1.18737 | 100.095 | 34.2339 | 4.6581 | 11.0938 | 1.04688 |
| sklearn | 181 | 1.42529 | 1.35975 | 2.53508 | 18.5803 | 1117.32 | 254.093 | 59.8653 | 140.109 | 1.46875 |
| sklearn_1t | 146 | 2.05648 | 2.02696 | 2.11454 | 1.79838 | 87.1277 | 30.1498 | 7.37215 | 139.297 | 0.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.22347 | 1.76528 |
| cpu_ms | 15.6482 | 1.51459 |
| minstructions | 7.42228 | 0.880701 |
| peak_rss_mib | 12.6296 | 12.5563 |
| work_rss_mib | 1.40299 | 0.537313 |
