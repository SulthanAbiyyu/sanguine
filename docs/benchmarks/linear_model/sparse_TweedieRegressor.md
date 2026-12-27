---
schema: sanguine-bench/v1
case: sparse_TweedieRegressor
module: linear_model
features: linear_model.TweedieRegressor
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.36e-05
max_rel_error: 3.91e-06
heap_allocs_per_run: 1139
heap_bytes_per_run: 32716472
---

# sparse_TweedieRegressor

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 17 | 17.7898 | 17.6032 | 19.965 | 18.2346 | 99.3581 | 560.37 | 71.4058 | 46.6094 | 2.29688 |
| sklearn | 13 | 24.5734 | 23.027 | 25.5642 | 268.635 | 1099.29 | 3803.77 | 863.117 | 184.438 | 2.48438 |
| sklearn_1t | 13 | 23.2142 | 23.119 | 23.3948 | 19.8028 | 85.2658 | 449.497 | 82.7264 | 183.406 | 1.40625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.38132 | 1.30492 |
| cpu_ms | 14.7322 | 1.086 |
| minstructions | 6.78795 | 0.802144 |
| peak_rss_mib | 3.95709 | 3.93496 |
| work_rss_mib | 1.08163 | 0.612245 |
