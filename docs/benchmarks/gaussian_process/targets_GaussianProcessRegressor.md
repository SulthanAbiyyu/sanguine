---
schema: sanguine-bench/v1
case: targets_GaussianProcessRegressor
module: gaussian_process
features: gaussian_process.GaussianProcessRegressor
workload: 600 rows, 4 columns, 3 targets, fits 3 numbers of the kernel, then predicts with standard deviations
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 4.38e-13
max_rel_error: 4.36e-13
heap_allocs_per_run: 8679
heap_bytes_per_run: 793921624
---

# targets_GaussianProcessRegressor

600 rows, 4 columns, 3 targets, fits 3 numbers of the kernel, then predicts with standard deviations

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 72.7703 | 71.7968 | 75.9798 | 155.41 | 211.078 | 1364.08 | 530.079 | 34.375 | 27.75 |
| sklearn | 5 | 224.813 | 219.367 | 251.919 | 243.228 | 104.846 | 3781.92 | 935.799 | 188.391 | 50.7188 |
| sklearn_1t | 5 | 223.639 | 212.319 | 243.276 | 225.592 | 99.8348 | 3769.57 | 887.473 | 185.375 | 47.7812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.08935 | 3.07322 |
| cpu_ms | 1.56508 | 1.4516 |
| minstructions | 2.7725 | 2.76344 |
| peak_rss_mib | 5.48045 | 5.39273 |
| work_rss_mib | 1.8277 | 1.72185 |
