---
schema: sanguine-bench/v1
case: SVR
module: svm
features: svm.SVR
workload: 4000 rows, 10 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 0.000736
max_rel_error: 0.000736
heap_allocs_per_run: 4137
heap_bytes_per_run: 119398208
---

# SVR

4000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 102.374 | 101.988 | 103.474 | 150.59 | 146.748 | 2631.34 | 562.814 | 106.578 | 99.5781 |
| sklearn | 5 | 492.575 | 487.705 | 515.195 | 497.67 | 100.283 | 13167.4 | 1965.9 | 184.609 | 46.9375 |
| sklearn_1t | 5 | 515.088 | 499.537 | 548.682 | 506.181 | 97.849 | 14010.3 | 1982.51 | 184.562 | 46.8281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.81151 | 5.03141 |
| cpu_ms | 3.30481 | 3.36133 |
| minstructions | 5.00406 | 5.32441 |
| peak_rss_mib | 1.73215 | 1.73171 |
| work_rss_mib | 0.471364 | 0.470265 |
