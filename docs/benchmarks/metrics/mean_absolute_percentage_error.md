---
schema: sanguine-bench/v1
case: mean_absolute_percentage_error
module: metrics
features: metrics.mean_absolute_percentage_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5.55e-16
max_rel_error: 5.55e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_absolute_percentage_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2546 | 0.111625 | 0.107959 | 0.152709 | 0.115149 | 97.739 | 1.42719 | 0.447961 | 4.0625 | 0.109375 |
| sklearn | 1273 | 0.213667 | 0.202125 | 0.325667 | 0.313719 | 133.337 | 3.92874 | 1.114 | 136.828 | 1.60938 |
| sklearn_1t | 1367 | 0.209166 | 0.203292 | 0.244708 | 0.162419 | 74.0645 | 3.85928 | 0.714986 | 135.672 | 0.765625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.91415 | 1.87383 |
| cpu_ms | 2.72446 | 1.41051 |
| minstructions | 2.75278 | 2.70411 |
| peak_rss_mib | 33.6808 | 33.3962 |
| work_rss_mib | 14.7143 | 7 |
