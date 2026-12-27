---
schema: sanguine-bench/v1
case: sparse_LogisticRegressionCV
module: linear_model
features: linear_model.LogisticRegressionCV
workload: 5000 rows, 1000 columns, 30 values a row, 2 classes, 5 splits, 2 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 1.04e-05
max_rel_error: 1.04e-05
heap_allocs_per_run: 40984
heap_bytes_per_run: 231908096
---

# sparse_LogisticRegressionCV

5000 rows, 1000 columns, 30 values a row, 2 classes, 5 splits, 2 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 101.327 | 100.913 | 101.769 | 101.114 | 99.7702 | 3247.36 | 401.189 | 15.2031 | 2.6875 |
| sklearn | 5 | 233.882 | 232.772 | 235.169 | 244.698 | 104.572 | 4161.96 | 904.49 | 145.75 | 2.01562 |
| sklearn_1t | 5 | 235.846 | 234.765 | 239.76 | 235.36 | 99.5739 | 4152.05 | 879.633 | 145.594 | 1.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.30819 | 2.32757 |
| cpu_ms | 2.42001 | 2.32766 |
| minstructions | 1.28165 | 1.27859 |
| peak_rss_mib | 9.58684 | 9.57657 |
| work_rss_mib | 0.75 | 0.709302 |
