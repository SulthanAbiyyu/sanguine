---
schema: sanguine-bench/v1
case: Exponentiation
module: gaussian_process
features: gaussian_process.kernels.Exponentiation
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.91e-11
max_rel_error: 2.2e-16
heap_allocs_per_run: 598
heap_bytes_per_run: 36775640
---

# Exponentiation

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 10.8719 | 8.23767 | 21.8735 | 75.4807 | 618.976 | 542.97 | 153.595 | 48.1562 | 34.0312 |
| sklearn | 9 | 33.5331 | 33.2998 | 34.7528 | 22.9506 | 68.0614 | 357.69 | 62.7306 | 197.672 | 36.0469 |
| sklearn_1t | 10 | 30.2239 | 28.2331 | 33.4301 | 86.3785 | 283.178 | 367.188 | 123.348 | 197.75 | 36.0312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.08438 | 2.78 |
| cpu_ms | 0.304059 | 1.14438 |
| minstructions | 0.658765 | 0.676259 |
| peak_rss_mib | 4.1048 | 4.10642 |
| work_rss_mib | 1.05923 | 1.05877 |
