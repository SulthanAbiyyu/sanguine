---
schema: sanguine-bench/v1
case: sparse_SVC
module: svm
features: svm.SVC
workload: 1200 rows in 5 groups, 1000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 1.39e-08
max_rel_error: 7.61e-09
heap_allocs_per_run: 1593
heap_bytes_per_run: 17240336
---

# sparse_SVC

1200 rows in 5 groups, 1000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 41 | 7.27588 | 6.502 | 8.13067 | 58.726 | 793.41 | 550.085 | 141.966 | 54 | 45.4219 |
| sklearn | 5 | 1197.46 | 1052.61 | 1628.06 | 1237.14 | 95.0499 | 4878.42 | 3111.58 | 143.25 | 4.57812 |
| sklearn_1t | 5 | 764.512 | 761.442 | 823.646 | 869.909 | 112.078 | 4883.66 | 3112.51 | 142.188 | 3.53125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 164.58 | 105.075 |
| cpu_ms | 21.0662 | 14.813 |
| minstructions | 8.86849 | 8.87801 |
| peak_rss_mib | 2.65278 | 2.6331 |
| work_rss_mib | 0.100791 | 0.0777434 |
