---
schema: sanguine-bench/v1
case: sparse_SelectFdr
module: feature_selection
features: feature_selection.SelectFdr
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 131
heap_bytes_per_run: 62817788
---

# sparse_SelectFdr

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 59 | 5.11154 | 4.79783 | 5.80071 | 9.69752 | 187.447 | 136.349 | 32.7338 | 139.125 | 24.9844 |
| sklearn | 22 | 13.1839 | 12.7478 | 13.6419 | 14.2556 | 101.423 | 225.291 | 50.3921 | 317.438 | 66.7969 |
| sklearn_1t | 23 | 13.5607 | 13.1546 | 14.0685 | 12.9452 | 94.9107 | 225.404 | 48.4917 | 315.344 | 64.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.57924 | 2.65295 |
| cpu_ms | 1.47003 | 1.3349 |
| minstructions | 1.6523 | 1.65313 |
| peak_rss_mib | 2.28167 | 2.26662 |
| work_rss_mib | 2.67355 | 2.58912 |
