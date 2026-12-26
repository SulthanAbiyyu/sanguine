---
schema: sanguine-bench/v1
case: PolynomialCountSketch
module: kernel_approximation
features: kernel_approximation.PolynomialCountSketch
workload: 5000 rows, 300 columns to 500, degree 2
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.44e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 974
heap_bytes_per_run: 27723224
---

# PolynomialCountSketch

5000 rows, 300 columns to 500, degree 2

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 35 | 8.72721 | 8.56858 | 9.24483 | 80.9276 | 924.081 | 1481.28 | 250.344 | 57.6719 | 39.875 |
| sklearn | 10 | 32.3919 | 32.0626 | 32.5312 | 36.0385 | 111.387 | 481.175 | 139.882 | 357.703 | 195.203 |
| sklearn_1t | 10 | 32.9309 | 32.4754 | 33.3876 | 28.4567 | 86.4023 | 473.642 | 122.374 | 357.406 | 195.109 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.7116 | 3.77336 |
| cpu_ms | 0.445318 | 0.351632 |
| minstructions | 0.324838 | 0.319752 |
| peak_rss_mib | 6.20238 | 6.19724 |
| work_rss_mib | 4.89538 | 4.89303 |
