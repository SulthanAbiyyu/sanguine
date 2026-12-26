---
schema: sanguine-bench/v1
case: clear_data_home
module: datasets
features: datasets.clear_data_home
workload: three folders, made and deleted
date: 2026-12-26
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
| sanguine | 1144 | 0.252729 | 0.226208 | 0.360125 | 0.261723 | 99.7664 | 4.41533 | 1.05771 | 6.70312 | 0.296875 |
| sklearn | 1153 | 0.251208 | 0.228041 | 0.3525 | 0.195326 | 75.1023 | 4.26764 | 0.922733 | 150.109 | 0.203125 |
| sklearn_1t | 1143 | 0.25175 | 0.227959 | 0.355417 | 0.194809 | 74.2399 | 4.30101 | 0.927847 | 150.031 | 0.046875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.993982 | 0.996126 |
| cpu_ms | 0.746307 | 0.744331 |
| minstructions | 0.96655 | 0.974106 |
| peak_rss_mib | 22.3939 | 22.3823 |
| work_rss_mib | 0.684211 | 0.157895 |
