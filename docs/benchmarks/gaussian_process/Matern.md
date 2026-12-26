---
schema: sanguine-bench/v1
case: Matern
module: gaussian_process
features: gaussian_process.kernels.Matern
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 8.73e-11
max_rel_error: 3.79e-16
heap_allocs_per_run: 955
heap_bytes_per_run: 25533576
---

# Matern

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 46 | 5.85956 | 4.58662 | 14.7333 | 24.6669 | 298.372 | 136.736 | 47.9093 | 32.4219 | 18.2969 |
| sklearn | 22 | 13.4752 | 13.2751 | 14.235 | 0 | 0 | 141.944 | 0 | 227.25 | 62.8438 |
| sklearn_1t | 10 | 35.0358 | 15.5961 | 64.7653 | 0 | 0 | 140.427 | 0 | 227.25 | 64.2656 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.2997 | 5.97925 |
| cpu_ms | 0 | 0 |
| minstructions | 1.03809 | 1.02699 |
| peak_rss_mib | 7.00916 | 7.00916 |
| work_rss_mib | 3.43467 | 3.51238 |
