---
schema: sanguine-bench/v1
case: quantile_transformer
module: preprocessing
features: preprocessing.QuantileTransformer
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-15
max_rel_error: 6.77e-16
heap_allocs_per_run: 37
heap_bytes_per_run: 2662912
---

# quantile_transformer

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 41 | 7.40171 | 7.351 | 7.45608 | 7.39719 | 99.9273 | 113.607 | 29.8415 | 11.25 | 3.57812 |
| sklearn | 11 | 28.146 | 27.7482 | 28.4056 | 22.395 | 79.5842 | 197.666 | 99.9586 | 139.234 | 3.89062 |
| sklearn_1t | 11 | 28.0371 | 27.5922 | 28.364 | 22.1232 | 78.9869 | 201.498 | 99.8911 | 138.734 | 3.21875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.80264 | 3.78793 |
| cpu_ms | 3.0275 | 2.99075 |
| minstructions | 1.73991 | 1.77364 |
| peak_rss_mib | 12.3764 | 12.3319 |
| work_rss_mib | 1.08734 | 0.899563 |
