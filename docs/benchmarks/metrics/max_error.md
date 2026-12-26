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
| sanguine | 10000 | 0.02525 | 0.025125 | 0.025375 | 0.025333 | 99.9216 | 0.525598 | 0.102222 | 8.57812 | 0.09375 |
| sklearn | 2353 | 0.126625 | 0.121292 | 0.132666 | 0.102469 | 80.5176 | 2.2421 | 0.442594 | 135.156 | 0 |
| sklearn_1t | 2358 | 0.126292 | 0.121708 | 0.132 | 0.113476 | 89.3346 | 2.27638 | 0.474464 | 135.188 | 0.09375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.01485 | 5.00166 |
| cpu_ms | 4.04487 | 4.47938 |
| minstructions | 4.2658 | 4.33102 |
| peak_rss_mib | 15.7559 | 15.7596 |
| work_rss_mib | 0 | 1 |
