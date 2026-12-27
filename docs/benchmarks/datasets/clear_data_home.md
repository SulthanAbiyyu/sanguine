---
schema: sanguine-bench/v1
case: clear_data_home
module: datasets
features: datasets.clear_data_home
workload: three folders, made and deleted
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 15
heap_bytes_per_run: 9624
---

# clear_data_home

three folders, made and deleted

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1138 | 0.253499 | 0.22525 | 0.362666 | 0.263676 | 99.972 | 4.32996 | 1.06463 | 7.04688 | 0.375 |
| sklearn | 1098 | 0.260417 | 0.219959 | 0.3575 | 0.251311 | 91.9873 | 4.3267 | 1.04937 | 135.578 | 0.015625 |
| sklearn_1t | 1122 | 0.255333 | 0.226792 | 0.370167 | 0.229127 | 85.7175 | 4.28726 | 0.976883 | 135.875 | 0.265625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.02729 | 1.00723 |
| cpu_ms | 0.953106 | 0.868973 |
| minstructions | 0.999248 | 0.99014 |
| peak_rss_mib | 19.2395 | 19.2816 |
| work_rss_mib | 0.0416667 | 0.708333 |
