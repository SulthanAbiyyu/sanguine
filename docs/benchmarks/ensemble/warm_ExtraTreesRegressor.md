---
schema: sanguine-bench/v1
case: warm_ExtraTreesRegressor
module: ensemble
features: ensemble.ExtraTreesRegressor
workload: 10000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 7.99e-15
max_rel_error: 1.67e-15
heap_allocs_per_run: 18595
heap_bytes_per_run: 110326494
---

# warm_ExtraTreesRegressor

10000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 423.25 | 399.685 | 508.092 | 3692.44 | 841.748 | 38137.6 | 11807.5 | 275.906 | 267.641 |
| sklearn | 5 | 2836.36 | 2831.7 | 3162.52 | 2865.68 | 98.7149 | 29742.2 | 11427.9 | 461.547 | 322.266 |
| sklearn_1t | 5 | 2790.35 | 2773.82 | 2836.59 | 2795.82 | 99.8494 | 29752 | 11266.8 | 459.734 | 320.484 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.70139 | 6.59267 |
| cpu_ms | 0.776094 | 0.757172 |
| minstructions | 0.779866 | 0.780121 |
| peak_rss_mib | 1.67284 | 1.66627 |
| work_rss_mib | 1.2041 | 1.19744 |
