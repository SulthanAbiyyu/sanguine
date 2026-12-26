---
schema: sanguine-bench/v1
case: VotingRegressor
module: ensemble
features: ensemble.VotingRegressor
workload: 20000 rows, 20 columns, ridge regression and a tree
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 6.11e-16
max_rel_error: 6.11e-16
heap_allocs_per_run: 172
heap_bytes_per_run: 12088156
---

# VotingRegressor

20000 rows, 20 columns, ridge regression and a tree

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 83 | 3.57558 | 3.19404 | 4.28508 | 11.8564 | 324.446 | 102.889 | 27.8452 | 23.3125 | 13.3281 |
| sklearn | 5 | 65.0645 | 64.014 | 67.0506 | 0 | 0 | 356.278 | 101.723 | 161.406 | 3.10938 |
| sklearn_1t | 5 | 99.1743 | 85.9453 | 100.921 | 88.5395 | 92.4166 | 368.204 | 246.658 | 163.047 | 4.79688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 18.1969 | 27.7365 |
| cpu_ms | 0 | 7.46764 |
| minstructions | 3.46274 | 3.57865 |
| peak_rss_mib | 6.92359 | 6.99397 |
| work_rss_mib | 0.233294 | 0.359906 |
