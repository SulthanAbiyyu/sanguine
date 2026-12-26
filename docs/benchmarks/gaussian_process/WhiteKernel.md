---
schema: sanguine-bench/v1
case: WhiteKernel
module: gaussian_process
features: gaussian_process.kernels.WhiteKernel
workload: 1000 rows, 5 columns, the kernel and its gradient summed with weights
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.71e-13
max_rel_error: 1.14e-15
heap_allocs_per_run: 7
heap_bytes_per_run: 80936
---

# WhiteKernel

1000 rows, 5 columns, the kernel and its gradient summed with weights

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.0055 | 0.005375 | 0.005833 | 0.00558894 | 99.2299 | 0.0491156 | 0.00813357 | 14.8906 | 0.765625 |
| sklearn | 98 | 2.75248 | 1.94108 | 5.00192 | 2.94632 | 96.3241 | 6.0618 | 11.3496 | 186.062 | 21.1406 |
| sklearn_1t | 109 | 2.16312 | 1.90217 | 6.13408 | 0 | 0 | 8.61217 | 3.31074 | 186.359 | 24.4688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 500.451 | 393.295 |
| cpu_ms | 527.17 | 0 |
| minstructions | 123.419 | 175.345 |
| peak_rss_mib | 12.4953 | 12.5152 |
| work_rss_mib | 27.6122 | 31.9592 |
