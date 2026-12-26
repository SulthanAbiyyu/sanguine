---
schema: sanguine-bench/v1
case: KernelRidge
module: kernel_ridge
features: kernel_ridge.KernelRidge
workload: 1000 rows, 10 columns, RBF kernel
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.51e-14
max_rel_error: 1.42e-14
heap_allocs_per_run: 48
heap_bytes_per_run: 28139320
---

# KernelRidge

1000 rows, 10 columns, RBF kernel

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 33 | 8.63408 | 8.54913 | 15.8437 | 16.552 | 180.702 | 218.02 | 58.4937 | 23.125 | 16.875 |
| sklearn | 22 | 13.8452 | 13.1769 | 14.1809 | 12.9465 | 93.5844 | 213.022 | 50.2789 | 164.562 | 25.0938 |
| sklearn_1t | 22 | 14.0188 | 13.4991 | 14.3925 | 11.7134 | 83.6916 | 215.9 | 47.9834 | 162.641 | 23.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.60355 | 1.62365 |
| cpu_ms | 0.782174 | 0.707676 |
| minstructions | 0.977075 | 0.990279 |
| peak_rss_mib | 7.11622 | 7.03311 |
| work_rss_mib | 1.48704 | 1.41481 |
