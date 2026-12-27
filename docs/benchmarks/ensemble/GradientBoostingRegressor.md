---
schema: sanguine-bench/v1
case: GradientBoostingRegressor
module: ensemble
features: ensemble.GradientBoostingRegressor
workload: 20000 rows, 20 columns, 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 4.44e-16
max_rel_error: 2.3e-16
heap_allocs_per_run: 25257
heap_bytes_per_run: 600367452
---

# GradientBoostingRegressor

20000 rows, 20 columns, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 162.256 | 161.549 | 162.998 | 495.503 | 305.529 | 8689.07 | 1691.19 | 24.4844 | 14.3281 |
| sklearn | 5 | 7082.51 | 6800.65 | 8199.65 | 7094.8 | 96.0945 | 49626.4 | 27619.4 | 144 | 3.17188 |
| sklearn_1t | 5 | 6975.23 | 6912.86 | 7003.42 | 6967.49 | 99.9416 | 49634.3 | 27635.2 | 144.234 | 3.40625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 43.6503 | 42.9892 |
| cpu_ms | 14.3184 | 14.0614 |
| minstructions | 5.71136 | 5.71227 |
| peak_rss_mib | 5.8813 | 5.89087 |
| work_rss_mib | 0.221374 | 0.237732 |
