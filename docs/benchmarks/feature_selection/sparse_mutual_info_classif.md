---
schema: sanguine-bench/v1
case: sparse_mutual_info_classif
module: feature_selection
features: feature_selection.mutual_info_classif
workload: 10000 rows, 500 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 2.87e-15
max_rel_error: 2.87e-15
heap_allocs_per_run: 1332
heap_bytes_per_run: 17095936
---

# sparse_mutual_info_classif

10000 rows, 500 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 44 | 6.55087 | 6.22633 | 8.13571 | 50.9302 | 737.007 | 563.238 | 163.329 | 25.6406 | 11.3125 |
| sklearn | 5 | 356.785 | 353.884 | 380.574 | 362.902 | 100.513 | 5431.17 | 1424.22 | 146.734 | 0.515625 |
| sklearn_1t | 5 | 363.538 | 354.082 | 383.079 | 359.145 | 98.0203 | 5457.66 | 1438.2 | 147.172 | 0.96875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 54.4638 | 55.4946 |
| cpu_ms | 7.12547 | 7.0517 |
| minstructions | 9.64276 | 9.6898 |
| peak_rss_mib | 5.72273 | 5.73979 |
| work_rss_mib | 0.0455801 | 0.0856354 |
