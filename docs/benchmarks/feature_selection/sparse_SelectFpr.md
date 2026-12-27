---
schema: sanguine-bench/v1
case: sparse_SelectFpr
module: feature_selection
features: feature_selection.SelectFpr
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
heap_bytes_per_run: 62320652
---

# sparse_SelectFpr

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 52 | 5.79898 | 5.33183 | 6.10417 | 10.8619 | 187.631 | 135.113 | 32.5828 | 138.875 | 24.7344 |
| sklearn | 19 | 15.9687 | 14.619 | 18.2168 | 17.8527 | 111.32 | 223.831 | 43.6931 | 315.203 | 63.3438 |
| sklearn_1t | 22 | 14.0555 | 13.0467 | 14.6328 | 11.7005 | 83.2904 | 224.385 | 44.9077 | 315.203 | 63.8438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.7537 | 2.42379 |
| cpu_ms | 1.6436 | 1.07721 |
| minstructions | 1.65662 | 1.66073 |
| peak_rss_mib | 2.26969 | 2.26969 |
| work_rss_mib | 2.56096 | 2.58117 |
