---
schema: sanguine-bench/v1
case: mean_tweedie_deviance_sqrt
module: metrics
features: none
workload: 100000 targets and predictions, power 1.5
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-11
max_abs_error: 6.94e-18
max_rel_error: 6.94e-18
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_tweedie_deviance_sqrt

100000 targets and predictions, power 1.5

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1653 | 0.180834 | 0.180375 | 0.183833 | 0.181627 | 100.083 | 3.17606 | 0.733669 | 5.17188 | 0.109375 |
| sklearn | 324 | 0.932167 | 0.902791 | 0.948042 | 0.770692 | 83.112 | 24.776 | 3.36081 | 134.969 | 0.09375 |
| sklearn_1t | 316 | 0.936521 | 0.904792 | 1.01771 | 0.903473 | 94.9705 | 25.0841 | 3.7189 | 136.75 | 1.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.15482 | 5.1789 |
| cpu_ms | 4.24327 | 4.97433 |
| minstructions | 7.80084 | 7.89785 |
| peak_rss_mib | 26.0967 | 26.4411 |
| work_rss_mib | 0.857143 | 16 |
