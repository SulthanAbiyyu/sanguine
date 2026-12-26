---
schema: sanguine-bench/v1
case: lasso_path
module: linear_model
features: linear_model.lasso_path
workload: 20000 rows, 100 columns, 100 penalties, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.92e-11
max_rel_error: 3.92e-11
heap_allocs_per_run: 129
heap_bytes_per_run: 412504
---

# lasso_path

20000 rows, 100 columns, 100 penalties, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 144 | 2.0794 | 2.05342 | 2.17842 | 2.08252 | 99.4749 | 39.7035 | 8.32501 | 23.1094 | 1.40625 |
| sklearn | 67 | 4.49258 | 4.39492 | 4.69775 | 3.66299 | 80.9256 | 53.5203 | 14.7953 | 170.781 | 16.3594 |
| sklearn_1t | 66 | 4.49794 | 4.35092 | 5.04329 | 3.8314 | 83.9692 | 52.3345 | 15.311 | 170.906 | 16.3281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.16052 | 2.1631 |
| cpu_ms | 1.75892 | 1.83979 |
| minstructions | 1.348 | 1.31813 |
| peak_rss_mib | 7.39013 | 7.39554 |
| work_rss_mib | 11.6333 | 11.6111 |
