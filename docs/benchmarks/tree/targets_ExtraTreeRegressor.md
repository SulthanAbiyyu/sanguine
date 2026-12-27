---
schema: sanguine-bench/v1
case: targets_ExtraTreeRegressor
module: tree
features: tree.ExtraTreeRegressor
workload: 50000 rows, 20 columns, 3 targets, at least 5 rows per leaf, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2906
heap_bytes_per_run: 21130864
---

# targets_ExtraTreeRegressor

50000 rows, 20 columns, 3 targets, at least 5 rows per leaf, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 58.0786 | 57.8291 | 59.4886 | 91.5283 | 156.809 | 1139.21 | 337.601 | 31.75 | 14.5 |
| sklearn | 5 | 86.8125 | 86.3581 | 87.1724 | 77.2712 | 88.9949 | 878.962 | 322.548 | 155.359 | 7.34375 |
| sklearn_1t | 5 | 86.9374 | 86.0145 | 87.0505 | 72.3697 | 83.4746 | 870.484 | 311.175 | 155.359 | 7.42188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.49474 | 1.49689 |
| cpu_ms | 0.844233 | 0.790681 |
| minstructions | 0.771552 | 0.76411 |
| peak_rss_mib | 4.89321 | 4.89321 |
| work_rss_mib | 0.506466 | 0.511853 |
