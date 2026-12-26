---
schema: sanguine-bench/v1
case: KernelRidge
module: kernel_ridge
features: kernel_ridge.KernelRidge
workload: 1000 rows, 10 columns, RBF kernel
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.95e-14
max_rel_error: 1.64e-14
heap_allocs_per_run: 172
heap_bytes_per_run: 32528920
---

# KernelRidge

1000 rows, 10 columns, RBF kernel

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 74 | 4.05581 | 3.97975 | 4.16342 | 10.8293 | 265.888 | 153.528 | 36.4498 | 23.9531 | 17.3906 |
| sklearn | 22 | 13.8427 | 13.156 | 14.0229 | 12.0047 | 87.0359 | 208.448 | 48.0623 | 180.641 | 24.9219 |
| sklearn_1t | 22 | 13.9059 | 13.5819 | 14.156 | 11.5921 | 83.3795 | 215.388 | 47.6188 | 180 | 24.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.41304 | 3.42863 |
| cpu_ms | 1.10854 | 1.07044 |
| minstructions | 1.35772 | 1.40292 |
| peak_rss_mib | 7.54142 | 7.51468 |
| work_rss_mib | 1.43306 | 1.39443 |
