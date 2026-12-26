---
schema: sanguine-bench/v1
case: GammaRegressor
module: linear_model
features: linear_model.GammaRegressor
workload: 20000 rows, 20 columns, tolerance 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 4.09e-09
max_rel_error: 4.09e-09
heap_allocs_per_run: 345
heap_bytes_per_run: 1231464
---

# GammaRegressor

20000 rows, 20 columns, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 231 | 1.28896 | 1.27992 | 1.41346 | 1.3101 | 100.562 | 38.1409 | 5.19583 | 11.1094 | 1.09375 |
| sklearn | 205 | 1.28521 | 1.22162 | 2.43204 | 16.3802 | 1118.89 | 226.581 | 52.7524 | 158.562 | 1.34375 |
| sklearn_1t | 211 | 1.41387 | 1.38342 | 1.46171 | 0.955028 | 67.1715 | 19.9114 | 4.15947 | 157.766 | 0.546875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.997091 | 1.09691 |
| cpu_ms | 12.503 | 0.728972 |
| minstructions | 5.94065 | 0.522049 |
| peak_rss_mib | 14.2729 | 14.2011 |
| work_rss_mib | 1.22857 | 0.5 |
