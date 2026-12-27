---
schema: sanguine-bench/v1
case: sparse_RFECV
module: feature_selection
features: feature_selection.RFECV
workload: 2000 rows, 60 columns, 6 values a row, Ridge, 5 splits
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 6.62e-12
max_rel_error: 6.62e-12
heap_allocs_per_run: 4874
heap_bytes_per_run: 17538556
---

# sparse_RFECV

2000 rows, 60 columns, 6 values a row, Ridge, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 112 | 2.61106 | 2.51454 | 3.04462 | 2.6573 | 98.6319 | 58.882 | 10.2169 | 9.20312 | 2.14062 |
| sklearn | 8 | 42.0388 | 41.1422 | 42.5793 | 36.2947 | 86.4638 | 580.561 | 138.926 | 137.922 | 0.8125 |
| sklearn_1t | 8 | 41.987 | 41.2558 | 43.284 | 35.3181 | 83.8679 | 595.783 | 138.067 | 137.812 | 0.734375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 16.1003 | 16.0804 |
| cpu_ms | 13.6585 | 13.291 |
| minstructions | 9.85974 | 10.1183 |
| peak_rss_mib | 14.9864 | 14.9745 |
| work_rss_mib | 0.379562 | 0.343066 |
