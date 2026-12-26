---
schema: sanguine-bench/v1
case: OneClassSVM
module: svm
features: svm.OneClassSVM
workload: 4000 rows, 10 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 1.07e-07
max_rel_error: 4.79e-09
heap_allocs_per_run: 1062
heap_bytes_per_run: 29784872
---

# OneClassSVM

4000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 24 | 12.8601 | 12.7753 | 13.0679 | 19.9157 | 154.518 | 360.978 | 73.845 | 36.1094 | 29.4375 |
| sklearn | 5 | 70.6295 | 69.2074 | 75.592 | 60.9037 | 85.3978 | 2084 | 255.217 | 167.016 | 12.9688 |
| sklearn_1t | 5 | 66.956 | 66.7919 | 67.4308 | 58.5542 | 87.3507 | 1980.55 | 249.034 | 167.094 | 13.1094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.49214 | 5.20648 |
| cpu_ms | 3.05808 | 2.9401 |
| minstructions | 5.7732 | 5.48661 |
| peak_rss_mib | 4.62527 | 4.62743 |
| work_rss_mib | 0.440552 | 0.445329 |
