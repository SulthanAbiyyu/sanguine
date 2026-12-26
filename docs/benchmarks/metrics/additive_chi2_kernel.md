---
schema: sanguine-bench/v1
case: additive_chi2_kernel
module: metrics
features: metrics.pairwise.additive_chi2_kernel
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.07e-14
max_rel_error: 9.11e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# additive_chi2_kernel

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 283 | 1.04937 | 1.00004 | 1.16017 | 9.21619 | 867.618 | 81.6745 | 30.1053 | 18.4844 | 15.8125 |
| sklearn | 24 | 12.6862 | 12.6278 | 13.0104 | 10.3583 | 81.4276 | 291.905 | 44.7431 | 148.719 | 14.8906 |
| sklearn_1t | 23 | 12.816 | 12.6456 | 16.2114 | 10.9227 | 81.1776 | 295.577 | 46.0374 | 148.969 | 15.1094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.0893 | 12.213 |
| cpu_ms | 1.12393 | 1.18516 |
| minstructions | 3.574 | 3.61896 |
| peak_rss_mib | 8.04565 | 8.05917 |
| work_rss_mib | 0.9417 | 0.955534 |
