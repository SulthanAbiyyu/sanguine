---
schema: sanguine-bench/v1
case: PairwiseKernel
module: gaussian_process
features: gaussian_process.kernels.PairwiseKernel
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0.0127
max_rel_error: 1.05e-07
heap_allocs_per_run: 20
heap_bytes_per_run: 24169688
---

# PairwiseKernel

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 195 | 1.57058 | 1.31671 | 1.67975 | 9.62315 | 622.974 | 73.9583 | 20.8232 | 38.2656 | 24.1406 |
| sklearn | 21 | 14.294 | 14.17 | 14.5904 | 0 | 0 | 305.622 | 39.0449 | 199.719 | 38.375 |
| sklearn_1t | 19 | 16.5869 | 13.3449 | 17.2817 | 0 | 0 | 308.708 | 38.7565 | 199.672 | 38.5312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.10107 | 10.561 |
| cpu_ms | 0 | 0 |
| minstructions | 4.13235 | 4.17409 |
| peak_rss_mib | 5.21927 | 5.21805 |
| work_rss_mib | 1.58964 | 1.59612 |
