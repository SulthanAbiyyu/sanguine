---
schema: sanguine-bench/v1
case: d2_absolute_error_score
module: metrics
features: metrics.d2_absolute_error_score
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3
heap_bytes_per_run: 1600080
---

# d2_absolute_error_score

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 988 | 0.302708 | 0.283167 | 0.313542 | 0.303063 | 99.7318 | 6.56203 | 1.22583 | 4.09375 | 0.109375 |
| sklearn | 44 | 6.8301 | 6.59729 | 7.15808 | 6.12396 | 89.5969 | 41.0026 | 25.8071 | 136.844 | 1.73438 |
| sklearn_1t | 44 | 6.90583 | 6.62225 | 7.12008 | 5.86124 | 84.9133 | 41.0238 | 25.4313 | 136.859 | 1.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 22.5633 | 22.8135 |
| cpu_ms | 20.2069 | 19.34 |
| minstructions | 6.24847 | 6.2517 |
| peak_rss_mib | 33.4275 | 33.4313 |
| work_rss_mib | 15.8571 | 16.5714 |
