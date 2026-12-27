---
schema: sanguine-bench/v1
case: sparse_FeatureUnion
module: pipeline
features: pipeline.FeatureUnion
workload: 50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Binarizer
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 37
heap_bytes_per_run: 202019952
---

# sparse_FeatureUnion

50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Binarizer

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 11.7575 | 11.7086 | 13.344 | 12.3538 | 101.971 | 301.581 | 49.0186 | 267.922 | 153.766 |
| sklearn | 12 | 26.5348 | 26.3696 | 29.8717 | 23.6868 | 87.2419 | 403.313 | 100.858 | 409.984 | 157.844 |
| sklearn_1t | 12 | 26.5079 | 26.1862 | 30.3418 | 23.4051 | 87.1156 | 411.356 | 99.0932 | 409.953 | 157.719 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.25683 | 2.25454 |
| cpu_ms | 1.91737 | 1.89456 |
| minstructions | 1.33733 | 1.364 |
| peak_rss_mib | 1.53024 | 1.53012 |
| work_rss_mib | 1.02652 | 1.02571 |
