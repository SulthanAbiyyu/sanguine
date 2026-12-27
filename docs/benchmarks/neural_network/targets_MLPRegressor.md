---
schema: sanguine-bench/v1
case: targets_MLPRegressor
module: neural_network
features: neural_network.MLPRegressor
workload: 4000 rows, 20 columns, 5 targets, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 1.78e-15
max_rel_error: 1.08e-15
heap_allocs_per_run: 4116
heap_bytes_per_run: 230618296
---

# targets_MLPRegressor

4000 rows, 20 columns, 5 targets, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 13 | 20.9919 | 20.8294 | 46.8158 | 23.216 | 94.805 | 324.84 | 74.8839 | 10.5312 | 3.25 |
| sklearn | 5 | 69.9937 | 69.6343 | 70.7587 | 60.8267 | 86.8351 | 815.915 | 225.756 | 141 | 3.1875 |
| sklearn_1t | 5 | 69.3302 | 68.8241 | 69.9625 | 63.005 | 90.9274 | 837.947 | 234.167 | 141.031 | 3.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.33432 | 3.30272 |
| cpu_ms | 2.62003 | 2.71386 |
| minstructions | 2.51174 | 2.57957 |
| peak_rss_mib | 13.3887 | 13.3917 |
| work_rss_mib | 0.980769 | 1.02885 |
