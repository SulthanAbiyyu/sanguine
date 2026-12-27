---
schema: sanguine-bench/v1
case: warm_HistGradientBoostingRegressor
module: ensemble
features: ensemble.HistGradientBoostingRegressor
workload: 100000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 26307
heap_bytes_per_run: 143759804
---

# warm_HistGradientBoostingRegressor

100000 rows, 20 columns, 50 trees and then 50 more, fit twice and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 246.369 | 237.819 | 250.584 | 944.421 | 384.994 | 10824.6 | 3034.62 | 74.125 | 49.875 |
| sklearn | 5 | 789.501 | 747.508 | 808.352 | 6079.57 | 779.979 | 59339.6 | 18523.5 | 187.359 | 32.6875 |
| sklearn_1t | 5 | 713.066 | 691.892 | 748.28 | 675.181 | 94.4053 | 9108.28 | 2562.92 | 181.844 | 27.1094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.20454 | 2.8943 |
| cpu_ms | 6.43735 | 0.714916 |
| minstructions | 5.48192 | 0.841442 |
| peak_rss_mib | 2.52761 | 2.4532 |
| work_rss_mib | 0.655388 | 0.543546 |
