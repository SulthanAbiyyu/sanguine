---
schema: sanguine-bench/v1
case: unique_labels
module: utils
features: utils.multiclass.unique_labels
workload: 1000000 labels, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 6
heap_bytes_per_run: 8008408
---

# unique_labels

1000000 labels, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 251 | 1.19242 | 1.17663 | 1.22621 | 1.19219 | 99.7069 | 37.603 | 4.81051 | 29.0156 | 0.125 |
| sklearn | 58 | 5.1895 | 5.11263 | 5.34296 | 2.9332 | 56.3551 | 77.7236 | 14.5875 | 172.891 | 7.76562 |
| sklearn_1t | 58 | 5.19069 | 5.12817 | 5.47167 | 3.27183 | 62.4628 | 79.0784 | 15.6045 | 173.188 | 7.96875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.35209 | 4.35308 |
| cpu_ms | 2.46036 | 2.74439 |
| minstructions | 2.06695 | 2.10298 |
| peak_rss_mib | 5.95854 | 5.96877 |
| work_rss_mib | 62.125 | 63.75 |
