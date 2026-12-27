---
schema: sanguine-bench/v1
case: sparse_SelectKBest
module: feature_selection
features: feature_selection.SelectKBest
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 93
heap_bytes_per_run: 44484692
---

# sparse_SelectKBest

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 57 | 5.14787 | 4.54725 | 6.75546 | 8.63571 | 163.058 | 117.348 | 26.0403 | 124.781 | 10.625 |
| sklearn | 13 | 24.1354 | 23.8882 | 25.0971 | 23.9099 | 98.6584 | 296.521 | 75.8513 | 257.906 | 6.875 |
| sklearn_1t | 14 | 22.5882 | 22.3028 | 22.8829 | 17.5829 | 77.8991 | 297.235 | 81.5948 | 257.922 | 6.92188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.68842 | 4.38787 |
| cpu_ms | 2.76873 | 2.03607 |
| minstructions | 2.52685 | 2.53294 |
| peak_rss_mib | 2.06687 | 2.06699 |
| work_rss_mib | 0.647059 | 0.651471 |
