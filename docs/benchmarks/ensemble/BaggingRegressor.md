---
schema: sanguine-bench/v1
case: BaggingRegressor
module: ensemble
features: ensemble.BaggingRegressor
workload: 20000 rows, 20 columns, 10 trees, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 508305
heap_bytes_per_run: 274148160
---

# BaggingRegressor

20000 rows, 20 columns, 10 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 390.36 | 382.269 | 446.022 | 577.397 | 143.93 | 6613.13 | 1554.41 | 48.1719 | 38.1406 |
| sklearn | 5 | 3695.04 | 3096.53 | 5073.81 | 3743.83 | 93.3594 | 20050.6 | 9046.17 | 234.203 | 76.625 |
| sklearn_1t | 5 | 3126.49 | 2934.57 | 3264.97 | 3032.47 | 97.5064 | 20043.5 | 8983.08 | 202.047 | 45.2344 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.46573 | 8.00924 |
| cpu_ms | 6.48398 | 5.25196 |
| minstructions | 3.03194 | 3.03086 |
| peak_rss_mib | 4.86182 | 4.19429 |
| work_rss_mib | 2.00901 | 1.18599 |
