---
schema: sanguine-bench/v1
case: polynomial_kernel
module: metrics
features: metrics.pairwise.polynomial_kernel
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 6.82e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# polynomial_kernel

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 909 | 0.328417 | 0.296875 | 0.352875 | 2.37169 | 718.54 | 30.5807 | 7.33945 | 18.4375 | 16.2188 |
| sklearn | 60 | 5.01042 | 4.97142 | 5.11717 | 4.77767 | 94.9629 | 150.603 | 18.7463 | 148.75 | 15.0156 |
| sklearn_1t | 60 | 5.00015 | 4.9685 | 5.08421 | 4.24139 | 84.5715 | 149.172 | 18.1585 | 148.766 | 14.8438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.2563 | 15.225 |
| cpu_ms | 2.01446 | 1.78834 |
| minstructions | 4.92477 | 4.87799 |
| peak_rss_mib | 8.0678 | 8.06864 |
| work_rss_mib | 0.925819 | 0.915222 |
