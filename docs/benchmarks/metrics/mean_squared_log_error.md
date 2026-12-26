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
max_abs_error: 6.38e-17
max_rel_error: 6.38e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_squared_log_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 269 | 1.09363 | 1.04958 | 1.293 | 1.10485 | 98.8446 | 29.7959 | 4.34523 | 5.07812 | 0.03125 |
| sklearn | 268 | 1.11408 | 1.094 | 1.16767 | 0.955517 | 85.0928 | 21.0869 | 4.11358 | 135.906 | 1.53125 |
| sklearn_1t | 269 | 1.11283 | 1.094 | 1.14279 | 0.754822 | 67.5919 | 21.157 | 3.52146 | 135.172 | 0.796875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.01871 | 1.01756 |
| cpu_ms | 0.864837 | 0.683189 |
| minstructions | 0.707713 | 0.710066 |
| peak_rss_mib | 26.7631 | 26.6185 |
| work_rss_mib | 49 | 25.5 |
