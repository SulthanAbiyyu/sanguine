---
schema: sanguine-bench/v1
case: with_callbacks
module: callback
features: callback.with_callbacks
workload: 1000 fits that only record a score
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4020
heap_bytes_per_run: 828912
---

# with_callbacks

1000 fits that only record a score

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2907 | 0.10275 | 0.100541 | 0.105583 | 0.103057 | 99.8905 | 2.56272 | 0.415821 | 7.625 | 1.3125 |
| sklearn | 16 | 16.0991 | 15.8616 | 28.7085 | 14.7995 | 78.6639 | 294.42 | 64.6236 | 155.891 | 1.46875 |
| sklearn_1t | 16 | 16.4232 | 16.0937 | 28.2018 | 16.7358 | 86.7159 | 308.413 | 70.0377 | 156.766 | 2.29688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 156.682 | 159.837 |
| cpu_ms | 143.605 | 162.393 |
| minstructions | 114.886 | 120.346 |
| peak_rss_mib | 20.4447 | 20.5594 |
| work_rss_mib | 1.11905 | 1.75 |
