---
schema: sanguine-bench/v1
case: RBF
module: gaussian_process
features: gaussian_process.kernels.RBF
workload: 1000 rows against 1000 rows, 5 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 29
heap_bytes_per_run: 8310992
---

# RBF

1000 rows against 1000 rows, 5 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 134 | 2.25775 | 1.98208 | 2.62529 | 3.31704 | 148.017 | 34.495 | 6.86158 | 15.3125 | 8.96875 |
| sklearn | 80 | 3.7625 | 3.63546 | 3.884 | 0 | 0 | 94.8537 | 11.0472 | 186.312 | 25 |
| sklearn_1t | 89 | 3.37462 | 3.35317 | 3.49679 | 0 | 0 | 94.2213 | 10.736 | 184.203 | 22.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.66648 | 1.49468 |
| cpu_ms | 0 | 0 |
| minstructions | 2.74978 | 2.73145 |
| peak_rss_mib | 12.1673 | 12.0296 |
| work_rss_mib | 2.78746 | 2.55749 |
