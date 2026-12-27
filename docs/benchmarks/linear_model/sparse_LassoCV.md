---
schema: sanguine-bench/v1
case: sparse_LassoCV
module: linear_model
features: linear_model.LassoCV
workload: 3000 rows, 1000 columns, 30 values a row, 5 splits, 20 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 4.83e-06
max_rel_error: 3.12e-06
heap_allocs_per_run: 1072
heap_bytes_per_run: 21552856
---

# sparse_LassoCV

3000 rows, 1000 columns, 30 values a row, 5 splits, 20 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 286.496 | 285.964 | 321.56 | 293.097 | 99.3871 | 8712.28 | 1166.62 | 11.9844 | 2.51562 |
| sklearn | 5 | 567.251 | 565.775 | 572.744 | 562.761 | 99.0561 | 8924.11 | 2270.01 | 140.203 | 0.53125 |
| sklearn_1t | 5 | 566.175 | 565.635 | 582.888 | 559.042 | 98.1636 | 8928.52 | 2257.29 | 140.359 | 0.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.97996 | 1.97621 |
| cpu_ms | 1.92005 | 1.90736 |
| minstructions | 1.02431 | 1.02482 |
| peak_rss_mib | 11.6988 | 11.7119 |
| work_rss_mib | 0.21118 | 0.223602 |
