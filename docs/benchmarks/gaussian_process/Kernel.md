---
schema: sanguine-bench/v1
case: Kernel
module: gaussian_process
features: gaussian_process.kernels.Kernel
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.85e-09
max_rel_error: 4.74e-14
heap_allocs_per_run: 249
heap_bytes_per_run: 24435296
---

# Kernel

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 50 | 5.60088 | 3.18696 | 8.60625 | 21.5978 | 358.885 | 135.171 | 45.9242 | 40.8281 | 26.7344 |
| sklearn | 8 | 38.0245 | 37.2529 | 38.5136 | 35.5774 | 93.6608 | 415.117 | 62.0007 | 258 | 94.8594 |
| sklearn_1t | 8 | 40.4877 | 36.868 | 46.1131 | 0.358 | 0.869915 | 395.103 | 42.262 | 256.953 | 94.8281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.78903 | 7.22882 |
| cpu_ms | 1.64727 | 0.0165758 |
| minstructions | 3.07106 | 2.92299 |
| peak_rss_mib | 6.31917 | 6.29353 |
| work_rss_mib | 3.54822 | 3.54705 |
