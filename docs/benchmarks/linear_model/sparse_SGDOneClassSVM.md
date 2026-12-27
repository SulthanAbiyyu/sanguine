---
schema: sanguine-bench/v1
case: sparse_SGDOneClassSVM
module: linear_model
features: linear_model.SGDOneClassSVM
workload: 20000 rows, 5000 columns, 50 values a row, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 6.94e-17
max_rel_error: 6.94e-17
heap_allocs_per_run: 26
heap_bytes_per_run: 1090824
---

# sparse_SGDOneClassSVM

20000 rows, 5000 columns, 50 values a row, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.0577 | 19.2125 | 24.5407 | 21.2536 | 100.478 | 357.514 | 63.7168 | 44.7031 | 0.390625 |
| sklearn | 17 | 17.9876 | 17.269 | 18.1785 | 14.2389 | 79.9418 | 229.433 | 56.2904 | 182 | 0.15625 |
| sklearn_1t | 19 | 15.7767 | 15.2458 | 16.3203 | 8.17655 | 51.6394 | 220.358 | 54.4522 | 181.984 | 0.015625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.896792 | 0.786564 |
| cpu_ms | 0.669956 | 0.384714 |
| minstructions | 0.641744 | 0.616362 |
| peak_rss_mib | 4.0713 | 4.07095 |
| work_rss_mib | 0.4 | 0.04 |
