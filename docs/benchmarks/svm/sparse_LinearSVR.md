---
schema: sanguine-bench/v1
case: sparse_LinearSVR
module: svm
features: svm.LinearSVR
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 6.38e-16
max_rel_error: 6.38e-16
heap_allocs_per_run: 40124
heap_bytes_per_run: 57606376
---

# sparse_LinearSVR

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 64.5869 | 61.9815 | 69.7418 | 65.9775 | 101.397 | 1051.52 | 256.369 | 61.5312 | 17.1406 |
| sklearn | 5 | 64.6148 | 62.688 | 65.728 | 49.8475 | 77.3192 | 736.134 | 233.916 | 198.984 | 16.0312 |
| sklearn_1t | 5 | 64.3872 | 63.8942 | 65.1735 | 47.956 | 74.4277 | 703.63 | 225.751 | 198.953 | 16.1094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.00043 | 0.996907 |
| cpu_ms | 0.755523 | 0.726854 |
| minstructions | 0.700068 | 0.669156 |
| peak_rss_mib | 3.23388 | 3.23337 |
| work_rss_mib | 0.935278 | 0.939836 |
