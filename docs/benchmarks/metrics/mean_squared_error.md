---
schema: sanguine-bench/v1
case: mean_squared_error
module: metrics
features: metrics.mean_squared_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.39e-17
max_rel_error: 1.39e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_squared_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.018583 | 0.0185 | 0.028666 | 0.019309 | 96.9293 | 0.725619 | 0.0740195 | 4.03125 | 0.078125 |
| sklearn | 1919 | 0.151041 | 0.14425 | 0.171 | 0.155834 | 99.8246 | 2.81693 | 0.62105 | 135.844 | 0.234375 |
| sklearn_1t | 1960 | 0.152438 | 0.14475 | 0.157916 | 0.154818 | 101.308 | 2.81802 | 0.616122 | 134.906 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.12791 | 8.20306 |
| cpu_ms | 8.07054 | 8.01796 |
| minstructions | 3.88211 | 3.88361 |
| peak_rss_mib | 33.6977 | 33.4651 |
| work_rss_mib | 3 | 0 |
