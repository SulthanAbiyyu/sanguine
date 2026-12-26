---
schema: sanguine-bench/v1
case: DotProduct
module: gaussian_process
features: gaussian_process.kernels.DotProduct
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.33e-10
max_rel_error: 3.64e-16
heap_allocs_per_run: 18
heap_bytes_per_run: 16129352
---

# DotProduct

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 398 | 0.737729 | 0.634667 | 0.961 | 3.09429 | 409.369 | 16.5037 | 6.47175 | 30.4688 | 16.4062 |
| sklearn | 197 | 1.45175 | 1.35658 | 1.73663 | 0 | 0 | 12.2059 | 3.33635 | 177.766 | 15.4688 |
| sklearn_1t | 133 | 2.22542 | 2.027 | 2.46208 | 0 | 0 | 13.5106 | 3.19427 | 176.906 | 14.9688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.96786 | 3.01658 |
| cpu_ms | 0 | 0 |
| minstructions | 0.739583 | 0.81864 |
| peak_rss_mib | 5.83436 | 5.80615 |
| work_rss_mib | 0.942857 | 0.912381 |
