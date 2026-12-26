---
schema: sanguine-bench/v1
case: root_mean_squared_log_error
module: metrics
features: metrics.root_mean_squared_log_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5.62e-16
max_rel_error: 5.62e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# root_mean_squared_log_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 286 | 1.04992 | 1.04438 | 1.06387 | 1.04931 | 99.7875 | 29.7669 | 4.24133 | 5.07812 | 0.03125 |
| sklearn | 251 | 1.1875 | 1.16512 | 1.237 | 1.06495 | 88.9509 | 22.6971 | 4.53561 | 135.125 | 0 |
| sklearn_1t | 252 | 1.18846 | 1.16808 | 1.22271 | 1.0166 | 85.205 | 22.9765 | 4.40132 | 134.938 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.13104 | 1.13195 |
| cpu_ms | 1.01491 | 0.968832 |
| minstructions | 0.762494 | 0.77188 |
| peak_rss_mib | 26.6092 | 26.5723 |
| work_rss_mib | 0 | 0 |
