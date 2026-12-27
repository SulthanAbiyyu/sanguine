---
schema: sanguine-bench/v1
case: sparse_GammaRegressor
module: linear_model
features: linear_model.GammaRegressor
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.14e-05
max_rel_error: 7.18e-06
heap_allocs_per_run: 1026
heap_bytes_per_run: 48794680
---

# sparse_GammaRegressor

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 17 | 17.7515 | 17.6551 | 20.1792 | 18.055 | 99.7028 | 548.067 | 71.4409 | 46.6094 | 2.28125 |
| sklearn | 14 | 22.5023 | 21.2751 | 26.9307 | 250.8 | 1099.69 | 3634.26 | 813.749 | 184.688 | 2.6875 |
| sklearn_1t | 14 | 21.4379 | 21.127 | 24.002 | 19.0129 | 88.1043 | 393.379 | 78.695 | 183.594 | 1.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.26763 | 1.20767 |
| cpu_ms | 13.8909 | 1.05306 |
| minstructions | 6.63105 | 0.717757 |
| peak_rss_mib | 3.96245 | 3.93899 |
| work_rss_mib | 1.17808 | 0.712329 |
