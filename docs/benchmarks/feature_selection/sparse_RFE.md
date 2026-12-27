---
schema: sanguine-bench/v1
case: sparse_RFE
module: feature_selection
features: feature_selection.RFE
workload: 2000 rows, 60 columns, 6 values a row, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1229
heap_bytes_per_run: 4569936
---

# sparse_RFE

2000 rows, 60 columns, 6 values a row, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 397 | 0.7395 | 0.724292 | 0.819 | 0.754153 | 99.7798 | 18.2047 | 2.87428 | 8.375 | 1.29688 |
| sklearn | 32 | 9.52146 | 9.27296 | 9.76225 | 7.94621 | 83.6403 | 139.056 | 30.6553 | 137.453 | 0.34375 |
| sklearn_1t | 32 | 9.40902 | 9.24683 | 9.72683 | 7.61558 | 80.871 | 132.815 | 29.3019 | 137.422 | 0.328125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.8755 | 12.7235 |
| cpu_ms | 10.5366 | 10.0982 |
| minstructions | 7.63845 | 7.29561 |
| peak_rss_mib | 16.4123 | 16.4086 |
| work_rss_mib | 0.26506 | 0.253012 |
