---
schema: sanguine-bench/v1
case: warm_GradientBoostingRegressor
module: ensemble
features: ensemble.GradientBoostingRegressor
workload: 20000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.88e-16
max_rel_error: 3.66e-16
heap_allocs_per_run: 24943
heap_bytes_per_run: 608544276
---

# warm_GradientBoostingRegressor

20000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 167.712 | 164.002 | 174.088 | 514.03 | 305.692 | 8831.03 | 1747.02 | 24.9062 | 14.7344 |
| sklearn | 5 | 6812.79 | 6805.98 | 6845.37 | 6809.16 | 99.8441 | 49596.5 | 27457.6 | 143.438 | 2.59375 |
| sklearn_1t | 5 | 6840.46 | 6823.7 | 6942.98 | 6844 | 99.7428 | 49651.6 | 27512.8 | 144.109 | 3.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 40.6219 | 40.7869 |
| cpu_ms | 13.2466 | 13.3144 |
| minstructions | 5.61617 | 5.6224 |
| peak_rss_mib | 5.7591 | 5.78607 |
| work_rss_mib | 0.176034 | 0.216331 |
