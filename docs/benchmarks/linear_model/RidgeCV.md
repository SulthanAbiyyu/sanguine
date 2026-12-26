---
schema: sanguine-bench/v1
case: RidgeCV
module: linear_model
features: linear_model.RidgeCV
workload: 20000 rows, 50 columns, 5 penalties
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.66e-14
max_rel_error: 1.6e-14
heap_allocs_per_run: 115
heap_bytes_per_run: 1249584
---

# RidgeCV

20000 rows, 50 columns, 5 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 128 | 2.35421 | 2.31442 | 2.39171 | 2.35158 | 99.8424 | 42.2114 | 8.31214 | 15.4375 | 1.29688 |
| sklearn | 43 | 7.06408 | 6.97262 | 7.34762 | 5.46623 | 76.8959 | 95.6008 | 23.3177 | 171.188 | 22.8906 |
| sklearn_1t | 38 | 7.45169 | 7.04338 | 10.654 | 5.96867 | 74.7795 | 92.7277 | 24.9568 | 170.766 | 22.7969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.00062 | 3.16526 |
| cpu_ms | 2.32449 | 2.53815 |
| minstructions | 2.26481 | 2.19675 |
| peak_rss_mib | 11.0891 | 11.0617 |
| work_rss_mib | 17.6506 | 17.5783 |
