---
schema: sanguine-bench/v1
case: median_absolute_error
module: metrics
features: metrics.median_absolute_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.39e-17
max_rel_error: 1.39e-17
heap_allocs_per_run: 17
heap_bytes_per_run: 2097336
---

# median_absolute_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1411 | 0.210375 | 0.199459 | 0.221208 | 0.211287 | 99.3177 | 5.23857 | 0.852488 | 5.75 | 1.76562 |
| sklearn | 373 | 0.757958 | 0.7065 | 1.08496 | 0.647997 | 80.5497 | 4.63414 | 2.84022 | 136.656 | 1.57812 |
| sklearn_1t | 393 | 0.759084 | 0.72425 | 0.806708 | 0.635553 | 83.1288 | 4.70905 | 2.8517 | 135.266 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.60289 | 3.60824 |
| cpu_ms | 3.06691 | 3.00801 |
| minstructions | 0.88462 | 0.89892 |
| peak_rss_mib | 23.7663 | 23.5245 |
| work_rss_mib | 0.893805 | 0 |
