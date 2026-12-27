---
schema: sanguine-bench/v1
case: sparse_GenericUnivariateSelect
module: feature_selection
features: feature_selection.GenericUnivariateSelect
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

# sparse_GenericUnivariateSelect

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 74 | 4.04006 | 3.92933 | 4.51738 | 6.86444 | 167.321 | 117.083 | 24.8837 | 122.484 | 8.32812 |
| sklearn | 14 | 21.5859 | 21.3858 | 21.8573 | 18.4293 | 85.3689 | 297.204 | 78.05 | 258.109 | 7.48438 |
| sklearn_1t | 14 | 21.4324 | 21.253 | 21.8156 | 17.9233 | 83.4718 | 296.694 | 76.0224 | 258.016 | 7.32812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.34297 | 5.30498 |
| cpu_ms | 2.68475 | 2.61103 |
| minstructions | 2.53839 | 2.53404 |
| peak_rss_mib | 2.10728 | 2.10652 |
| work_rss_mib | 0.898687 | 0.879925 |
