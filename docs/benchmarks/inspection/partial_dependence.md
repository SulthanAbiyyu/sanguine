---
schema: sanguine-bench/v1
case: partial_dependence
module: inspection
features: inspection.partial_dependence
workload: A tree with 6 levels, 5000 rows, 20 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.58e-16
max_rel_error: 4.58e-16
heap_allocs_per_run: 214
heap_bytes_per_run: 75374240
---

# partial_dependence

A tree with 6 levels, 5000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.4397 | 19.0161 | 21.471 | 35.7809 | 183.247 | 715.525 | 127.898 | 44.7031 | 33.8438 |
| sklearn | 7 | 45.1805 | 42.9265 | 56.6823 | 31.3336 | 66.6996 | 824.723 | 140.166 | 189.5 | 34.8438 |
| sklearn_1t | 7 | 43.305 | 43.0679 | 44.0733 | 28.3129 | 65.113 | 839.508 | 132.936 | 189.719 | 35.1562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.32414 | 2.22766 |
| cpu_ms | 0.875709 | 0.791285 |
| minstructions | 1.15261 | 1.17327 |
| peak_rss_mib | 4.23908 | 4.24397 |
| work_rss_mib | 1.02955 | 1.03878 |
