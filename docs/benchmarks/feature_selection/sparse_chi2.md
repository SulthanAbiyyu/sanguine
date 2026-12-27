---
schema: sanguine-bench/v1
case: sparse_chi2
module: feature_selection
features: feature_selection.chi2
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.23e-11
max_rel_error: 6.11e-14
heap_allocs_per_run: 39
heap_bytes_per_run: 1187444
---

# sparse_chi2

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 137 | 2.1675 | 2.07954 | 2.43808 | 4.89199 | 222.001 | 66.1734 | 17.1323 | 119.281 | 5.15625 |
| sklearn | 18 | 17.4427 | 17.1227 | 19.0635 | 14.7877 | 84.3926 | 233.351 | 62.7889 | 256.094 | 5.21875 |
| sklearn_1t | 18 | 17.206 | 16.9758 | 17.4534 | 14.2799 | 82.9561 | 232.733 | 60.5801 | 256.281 | 5.60938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.04739 | 7.93817 |
| cpu_ms | 3.02285 | 2.91904 |
| minstructions | 3.52635 | 3.51701 |
| peak_rss_mib | 2.14697 | 2.14855 |
| work_rss_mib | 1.01212 | 1.08788 |
