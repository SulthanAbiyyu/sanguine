---
schema: sanguine-bench/v1
case: sparse_SequentialFeatureSelector
module: feature_selection
features: feature_selection.SequentialFeatureSelector
workload: 1000 rows, 3 of 12 columns, 4 values a row, Ridge, 5 splits
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 11553
heap_bytes_per_run: 20253608
---

# sparse_SequentialFeatureSelector

1000 rows, 3 of 12 columns, 4 values a row, Ridge, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 82 | 3.62023 | 3.57063 | 4.07221 | 3.67588 | 99.6339 | 74.6411 | 14.5831 | 7.59375 | 0.796875 |
| sklearn | 5 | 108.691 | 107.778 | 119.925 | 101.44 | 91.5965 | 1473.47 | 419.53 | 137.578 | 0.34375 |
| sklearn_1t | 5 | 108.796 | 107.351 | 122.403 | 106.1 | 95.3879 | 1510.95 | 432.532 | 137.688 | 0.390625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 30.0232 | 30.0522 |
| cpu_ms | 27.5961 | 28.8639 |
| minstructions | 19.7408 | 20.2429 |
| peak_rss_mib | 18.1173 | 18.1317 |
| work_rss_mib | 0.431373 | 0.490196 |
