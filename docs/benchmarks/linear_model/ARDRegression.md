---
schema: sanguine-bench/v1
case: ARDRegression
module: linear_model
features: linear_model.ARDRegression
workload: 20000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.02e-14
max_rel_error: 1.21e-14
heap_allocs_per_run: 157
heap_bytes_per_run: 1932432
---

# ARDRegression

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 292 | 1.02737 | 1.01117 | 1.04154 | 1.02742 | 99.8291 | 18.8447 | 3.65469 | 14.9219 | 0.765625 |
| sklearn | 36 | 8.5054 | 8.39629 | 8.99367 | 7.22638 | 84.4109 | 98.6301 | 30.4582 | 163.656 | 15.6719 |
| sklearn_1t | 36 | 8.50058 | 8.37029 | 8.65896 | 7.12522 | 83.8292 | 98.2754 | 30.2634 | 163.734 | 15.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.27876 | 8.27408 |
| cpu_ms | 7.03352 | 6.93506 |
| minstructions | 5.23383 | 5.21501 |
| peak_rss_mib | 10.9675 | 10.9728 |
| work_rss_mib | 20.4694 | 20.3265 |
