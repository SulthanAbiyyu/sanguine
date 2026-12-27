---
schema: sanguine-bench/v1
case: sparse_PCA
module: decomposition
features: decomposition.PCA
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.89e-16
max_rel_error: 3.89e-16
heap_allocs_per_run: 6939
heap_bytes_per_run: 174567160
---

# sparse_PCA

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 262.256 | 217.605 | 278.911 | 1362.89 | 542.688 | 7269.09 | 3233.84 | 71.8906 | 27.1719 |
| sklearn | 5 | 388.148 | 386.752 | 402.753 | 391.811 | 99.5764 | 6934.79 | 1451.85 | 190.125 | 7.76562 |
| sklearn_1t | 5 | 429.311 | 407.14 | 441.531 | 373.691 | 87.3672 | 6899.38 | 1446.78 | 189.594 | 7.23438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.48004 | 1.63699 |
| cpu_ms | 0.287485 | 0.274189 |
| minstructions | 0.954011 | 0.949139 |
| peak_rss_mib | 2.64464 | 2.63725 |
| work_rss_mib | 0.285796 | 0.266245 |
