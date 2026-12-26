---
schema: sanguine-bench/v1
case: learning_curve
module: model_selection
features: model_selection.learning_curve
workload: 20000 rows, 20 columns, 5 splits, ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 1039
heap_bytes_per_run: 64257024
---

# learning_curve

20000 rows, 20 columns, 5 splits, ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 31 | 9.72692 | 9.67983 | 9.77704 | 9.70622 | 99.7617 | 225.691 | 36.4829 | 17.7031 | 8.1875 |
| sklearn | 13 | 24.3414 | 24.063 | 25.1976 | 20.8509 | 85.2398 | 405.818 | 87.0296 | 150.812 | 7.6875 |
| sklearn_1t | 13 | 24.6594 | 24.4866 | 25.0293 | 25.4638 | 103.042 | 419.068 | 101.117 | 150.719 | 7.46875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.50248 | 2.53517 |
| cpu_ms | 2.1482 | 2.62345 |
| minstructions | 1.79811 | 1.85683 |
| peak_rss_mib | 8.51898 | 8.51368 |
| work_rss_mib | 0.938931 | 0.912214 |
