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
max_abs_error: 2.08e-17
max_rel_error: 2.08e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# root_mean_squared_log_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 658 | 0.39175 | 0.375042 | 0.821041 | 0.442472 | 96.9907 | 8.58164 | 1.65717 | 5.10938 | 0.0625 |
| sklearn | 244 | 1.19575 | 1.17121 | 1.41467 | 0.691796 | 56.098 | 23.024 | 3.6878 | 135.984 | 0.25 |
| sklearn_1t | 232 | 1.20079 | 1.17429 | 1.80838 | 0.487661 | 37.7231 | 22.9285 | 3.14145 | 136.656 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.05233 | 3.0652 |
| cpu_ms | 1.56348 | 1.10213 |
| minstructions | 2.68294 | 2.67181 |
| peak_rss_mib | 26.6147 | 26.7462 |
| work_rss_mib | 4 | 0 |
