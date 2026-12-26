---
schema: sanguine-bench/v1
case: pairwise_kernels
module: metrics
features: metrics.pairwise.pairwise_kernels
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 9.71e-17
max_rel_error: 9.71e-17
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_kernels

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 460 | 0.615687 | 0.525042 | 0.902542 | 4.6809 | 717.767 | 59.7334 | 14.8481 | 18.4062 | 16.2031 |
| sklearn | 91 | 3.29342 | 3.23096 | 3.4625 | 2.54336 | 76.8317 | 75.1898 | 11.0671 | 149.234 | 14.7656 |
| sklearn_1t | 90 | 3.29665 | 3.23204 | 3.6315 | 2.33247 | 69.8335 | 74.9212 | 10.5319 | 149.25 | 15 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.34917 | 5.35442 |
| cpu_ms | 0.543348 | 0.498296 |
| minstructions | 1.25876 | 1.25426 |
| peak_rss_mib | 8.10781 | 8.10866 |
| work_rss_mib | 0.911283 | 0.925747 |
