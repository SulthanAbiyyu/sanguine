---
schema: sanguine-bench/v1
case: Lasso
module: linear_model
features: linear_model.Lasso
workload: 20000 rows, 100 columns, tolerance 1e-10
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.84e-13
max_rel_error: 2.84e-13
heap_allocs_per_run: 34
heap_bytes_per_run: 822880
---

# Lasso

20000 rows, 100 columns, tolerance 1e-10

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 147 | 2.01737 | 1.95317 | 2.13496 | 2.03969 | 99.7633 | 46.3052 | 7.75479 | 22.5938 | 0.859375 |
| sklearn | 56 | 5.39723 | 5.35467 | 5.68567 | 4.27591 | 78.7227 | 48.0955 | 18.6954 | 169.766 | 15.2031 |
| sklearn_1t | 56 | 5.29965 | 5.23542 | 5.99383 | 4.22672 | 78.7732 | 45.9937 | 18.4041 | 169.969 | 15.4844 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.67537 | 2.627 |
| cpu_ms | 2.09635 | 2.07224 |
| minstructions | 1.03866 | 0.993272 |
| peak_rss_mib | 7.51383 | 7.52282 |
| work_rss_mib | 17.6909 | 18.0182 |
