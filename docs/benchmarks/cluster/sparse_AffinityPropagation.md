---
schema: sanguine-bench/v1
case: sparse_AffinityPropagation
module: cluster
features: cluster.AffinityPropagation
workload: 1000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 372
heap_bytes_per_run: 55215960
---

# sparse_AffinityPropagation

1000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 19 | 16.0645 | 15.3449 | 18.1478 | 61.3726 | 372.447 | 771.974 | 205.396 | 51.6719 | 43.4844 |
| sklearn | 5 | 73.4172 | 72.5143 | 74.2579 | 68.179 | 92.9116 | 1141.94 | 281.798 | 195.375 | 57.9062 |
| sklearn_1t | 5 | 73.0689 | 71.8206 | 74.6891 | 65.2957 | 89.3796 | 1114.24 | 271.924 | 195.344 | 57.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.57014 | 4.54846 |
| cpu_ms | 1.1109 | 1.06392 |
| minstructions | 1.47925 | 1.44337 |
| peak_rss_mib | 3.78107 | 3.78047 |
| work_rss_mib | 1.33166 | 1.3295 |
