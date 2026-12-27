---
schema: sanguine-bench/v1
case: trends_DecisionTreeRegressor
module: tree
features: tree.DecisionTreeRegressor
workload: 20000 rows, 20 columns, one pushing up and one down, at least 5 rows per leaf, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 5.83e-16
max_rel_error: 5.83e-16
heap_allocs_per_run: 13399
heap_bytes_per_run: 17042628
---

# trends_DecisionTreeRegressor

20000 rows, 20 columns, one pushing up and one down, at least 5 rows per leaf, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 21.1183 | 20.934 | 21.3952 | 35.0975 | 165.952 | 644.078 | 129.093 | 23.1094 | 13.0625 |
| sklearn | 5 | 291.569 | 291.499 | 292.117 | 288.366 | 98.8721 | 2511.8 | 1177.67 | 142.953 | 2.26562 |
| sklearn_1t | 5 | 287.924 | 287.495 | 289.043 | 282.731 | 98.1512 | 2535.93 | 1169.05 | 142.922 | 2.21875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.8064 | 13.6338 |
| cpu_ms | 8.21615 | 8.05558 |
| minstructions | 3.89983 | 3.9373 |
| peak_rss_mib | 6.18594 | 6.18458 |
| work_rss_mib | 0.173445 | 0.169856 |
