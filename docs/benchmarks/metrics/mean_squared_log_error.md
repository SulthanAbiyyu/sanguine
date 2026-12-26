---
schema: sanguine-bench/v1
case: mean_squared_log_error
module: metrics
features: metrics.mean_squared_log_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.6e-18
max_rel_error: 2.6e-18
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_squared_log_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 762 | 0.380542 | 0.368791 | 0.417083 | 0.388916 | 98.674 | 8.55754 | 1.5568 | 5.10938 | 0.0625 |
| sklearn | 235 | 1.14808 | 1.09983 | 1.91371 | 1.35286 | 105.456 | 21.7034 | 5.30341 | 136.594 | 1.65625 |
| sklearn_1t | 247 | 1.12925 | 1.09029 | 1.62333 | 1.19526 | 98.2967 | 21.5612 | 4.83512 | 137.641 | 2.42188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.01697 | 2.96748 |
| cpu_ms | 3.47854 | 3.07331 |
| minstructions | 2.53617 | 2.51955 |
| peak_rss_mib | 26.7339 | 26.9388 |
| work_rss_mib | 26.5 | 38.75 |
