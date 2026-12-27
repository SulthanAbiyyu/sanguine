---
schema: sanguine-bench/v1
case: MLPRegressor
module: neural_network
features: neural_network.MLPRegressor
workload: 4000 rows, 20 columns, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 1.33e-15
max_rel_error: 8.88e-16
heap_allocs_per_run: 4118
heap_bytes_per_run: 223659560
---

# MLPRegressor

4000 rows, 20 columns, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 17 | 18.3516 | 18.2523 | 18.4615 | 18.3508 | 100.018 | 284.225 | 62.5172 | 8.98438 | 1.71875 |
| sklearn | 5 | 68.5414 | 68.2595 | 68.9376 | 64.1545 | 93.5523 | 897.513 | 241.603 | 140.891 | 3.04688 |
| sklearn_1t | 5 | 67.7605 | 67.7086 | 68.2875 | 62.4018 | 91.9257 | 896.408 | 235.675 | 141.094 | 3.39062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.7349 | 3.69235 |
| cpu_ms | 3.49601 | 3.4005 |
| minstructions | 3.15775 | 3.15387 |
| peak_rss_mib | 15.6817 | 15.7043 |
| work_rss_mib | 1.77273 | 1.97273 |
