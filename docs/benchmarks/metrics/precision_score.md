---
schema: sanguine-bench/v1
case: precision_score
module: metrics
features: metrics.precision_score
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 15
heap_bytes_per_run: 6248
---

# precision_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1311 | 0.213 | 0.212417 | 0.290125 | 0.226613 | 98.9741 | 5.93404 | 0.884269 | 6.32812 | 0.203125 |
| sklearn | 98 | 3.00498 | 2.92183 | 3.46058 | 3.823 | 124.408 | 65.0537 | 14.7824 | 136.75 | 1.64062 |
| sklearn_1t | 99 | 2.97042 | 2.92379 | 3.38262 | 2.41472 | 79.4139 | 64.8867 | 10.5886 | 135.812 | 0.546875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.1079 | 13.9456 |
| cpu_ms | 16.8702 | 10.6557 |
| minstructions | 10.9628 | 10.9347 |
| peak_rss_mib | 21.6099 | 21.4617 |
| work_rss_mib | 8.07692 | 2.69231 |
