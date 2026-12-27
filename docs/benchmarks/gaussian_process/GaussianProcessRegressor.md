---
schema: sanguine-bench/v1
case: GaussianProcessRegressor
module: gaussian_process
features: gaussian_process.GaussianProcessRegressor
workload: 600 rows, 4 columns, fits 3 numbers of the kernel, then predicts with standard deviations
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 9.09e-13
max_rel_error: 9.09e-13
heap_allocs_per_run: 8772
heap_bytes_per_run: 794530576
---

# GaussianProcessRegressor

600 rows, 4 columns, fits 3 numbers of the kernel, then predicts with standard deviations

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 64.6143 | 64.4551 | 109.175 | 138.704 | 185.234 | 1229.38 | 477.575 | 37.6719 | 31.0469 |
| sklearn | 5 | 149.201 | 143.71 | 182.111 | 177.434 | 112.983 | 2245.64 | 672.235 | 178.656 | 40.9375 |
| sklearn_1t | 5 | 153.864 | 147.98 | 157.627 | 147.863 | 96.9222 | 2249.16 | 593.281 | 176.125 | 38.4531 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.30911 | 2.38126 |
| cpu_ms | 1.27923 | 1.06603 |
| minstructions | 1.82665 | 1.82951 |
| peak_rss_mib | 4.74243 | 4.67524 |
| work_rss_mib | 1.31857 | 1.23855 |
