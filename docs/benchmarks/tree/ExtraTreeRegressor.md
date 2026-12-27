---
schema: sanguine-bench/v1
case: ExtraTreeRegressor
module: tree
features: tree.ExtraTreeRegressor
workload: 50000 rows, 20 columns, at least 5 rows per leaf, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.88e-16
max_rel_error: 3.6e-16
heap_allocs_per_run: 2995
heap_bytes_per_run: 14801360
---

# ExtraTreeRegressor

50000 rows, 20 columns, at least 5 rows per leaf, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 40.453 | 40.1209 | 41.0486 | 69.8941 | 172.573 | 754.868 | 253.876 | 28.0469 | 13 |
| sklearn | 5 | 82.3624 | 82.3002 | 83.5253 | 72.755 | 88.0529 | 876.139 | 307.637 | 153.688 | 8.03125 |
| sklearn_1t | 5 | 83.4529 | 82.1152 | 83.6584 | 76.538 | 91.942 | 878.373 | 317.098 | 153.75 | 8.04688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.036 | 2.06296 |
| cpu_ms | 1.04093 | 1.09506 |
| minstructions | 1.16065 | 1.16361 |
| peak_rss_mib | 5.47967 | 5.48189 |
| work_rss_mib | 0.617788 | 0.61899 |
