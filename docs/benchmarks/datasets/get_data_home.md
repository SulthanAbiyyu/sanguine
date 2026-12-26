---
schema: sanguine-bench/v1
case: get_data_home
module: datasets
features: datasets.get_data_home
workload: a folder that is there
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 200
---

# get_data_home

a folder that is there

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.002167 | 0.002083 | 0.002209 | 0.0020483 | 94.5021 | 0.0405378 | 0.0084855 | 6.96875 | 0.5625 |
| sklearn | 10000 | 0.01325 | 0.012708 | 0.015167 | 0.00786371 | 57.1789 | 0.237561 | 0.0401306 | 149.828 | 0 |
| sklearn_1t | 10000 | 0.012708 | 0.012334 | 0.012917 | 0.00861594 | 67.7072 | 0.238747 | 0.0426727 | 149.938 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.11444 | 5.86433 |
| cpu_ms | 3.83915 | 4.20639 |
| minstructions | 5.86023 | 5.88949 |
| peak_rss_mib | 21.5 | 21.5157 |
| work_rss_mib | 0 | 0 |
