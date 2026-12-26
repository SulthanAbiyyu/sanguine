---
schema: sanguine-bench/v1
case: GradientBoostingRegressor
module: ensemble
features: ensemble.GradientBoostingRegressor
workload: 20000 rows, 20 columns, 100 trees, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 4.44e-16
max_rel_error: 2.3e-16
heap_allocs_per_run: 17849
heap_bytes_per_run: 577700676
---

# GradientBoostingRegressor

20000 rows, 20 columns, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 185.207 | 172.588 | 200.904 | 596.364 | 318.749 | 7816.02 | 1669.58 | 24.125 | 14.0781 |
| sklearn | 5 | 9081.54 | 7952.94 | 12292.3 | 9036.65 | 94.2696 | 49679.4 | 27681.3 | 158.984 | 2.54688 |
| sklearn_1t | 5 | 8784.66 | 8246.07 | 9710.68 | 8854.35 | 100.586 | 49732.6 | 27818.1 | 159.234 | 2.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 49.0346 | 47.4317 |
| cpu_ms | 15.1529 | 14.8472 |
| minstructions | 6.3561 | 6.36291 |
| peak_rss_mib | 6.59003 | 6.60039 |
| work_rss_mib | 0.18091 | 0.206437 |
