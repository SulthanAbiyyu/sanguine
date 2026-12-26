---
schema: sanguine-bench/v1
case: max_error
module: metrics
features: metrics.max_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# max_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.025167 | 0.025041 | 0.025375 | 0.025329 | 100.235 | 0.525751 | 0.102286 | 4.03125 | 0.078125 |
| sklearn | 2396 | 0.124916 | 0.121292 | 0.128125 | 0.11264 | 90.0925 | 2.24549 | 0.467102 | 135.297 | 0 |
| sklearn_1t | 2323 | 0.128708 | 0.122875 | 0.1325 | 0.1094 | 84.8528 | 2.2623 | 0.470619 | 134.953 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.96348 | 5.11416 |
| cpu_ms | 4.4471 | 4.31917 |
| minstructions | 4.27102 | 4.30298 |
| peak_rss_mib | 33.562 | 33.4767 |
| work_rss_mib | 0 | 0 |
