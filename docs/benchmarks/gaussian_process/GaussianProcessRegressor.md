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
heap_allocs_per_run: 7978
heap_bytes_per_run: 788083120
---

# GaussianProcessRegressor

600 rows, 4 columns, fits 3 numbers of the kernel, then predicts with standard deviations

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 104.981 | 103.477 | 108.021 | 224.693 | 213.465 | 1279.25 | 521.95 | 33.5781 | 27.2188 |
| sklearn | 5 | 219.479 | 189.517 | 232.243 | 127.547 | 60.3242 | 2227.94 | 631.061 | 192.156 | 38.1719 |
| sklearn_1t | 5 | 213.448 | 207.84 | 230.092 | 75.0588 | 34.7724 | 2199.08 | 575.202 | 191.594 | 37.7188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.09067 | 2.03322 |
| cpu_ms | 0.567649 | 0.334051 |
| minstructions | 1.74161 | 1.71904 |
| peak_rss_mib | 5.72266 | 5.70591 |
| work_rss_mib | 1.40241 | 1.38576 |
