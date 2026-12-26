---
schema: sanguine-bench/v1
case: BayesianRidge
module: linear_model
features: linear_model.BayesianRidge
workload: 20000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.29e-14
max_rel_error: 1.48e-14
heap_allocs_per_run: 166
heap_bytes_per_run: 1915832
---

# BayesianRidge

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 208 | 1.44479 | 1.4195 | 1.47725 | 1.44565 | 99.863 | 30.9703 | 5.40131 | 14.9375 | 0.84375 |
| sklearn | 26 | 11.8682 | 11.3722 | 12.7591 | 25.2907 | 211.371 | 234.735 | 88.2833 | 179.719 | 31.6562 |
| sklearn_1t | 22 | 14.0555 | 13.8962 | 14.2308 | 11.5214 | 81.8438 | 186.665 | 48.3832 | 178.906 | 30.9219 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.21445 | 9.72838 |
| cpu_ms | 17.4943 | 7.96969 |
| minstructions | 7.57935 | 6.02724 |
| peak_rss_mib | 12.0314 | 11.977 |
| work_rss_mib | 37.5185 | 36.6481 |
