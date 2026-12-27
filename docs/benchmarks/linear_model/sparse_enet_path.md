---
schema: sanguine-bench/v1
case: sparse_enet_path
module: linear_model
features: linear_model.enet_path
workload: 10000 rows, 300 columns, 20 values a row, 100 penalties, tolerance 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 1.52e-07
max_rel_error: 1.46e-07
heap_allocs_per_run: 144
heap_bytes_per_run: 2051208
---

# sparse_enet_path

10000 rows, 300 columns, 20 values a row, 100 penalties, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 244.694 | 238.673 | 258.297 | 246.172 | 100.036 | 6588.6 | 965.999 | 14.8281 | 0.421875 |
| sklearn | 5 | 4783.83 | 4776.59 | 4804.79 | 4778.65 | 99.7803 | 53164.7 | 19246.1 | 148.547 | 0.40625 |
| sklearn_1t | 5 | 4806.47 | 4786.45 | 4812.56 | 4788.59 | 99.7642 | 53196.3 | 19275.3 | 148.719 | 0.53125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 19.5502 | 19.6427 |
| cpu_ms | 19.4119 | 19.4522 |
| minstructions | 8.06919 | 8.07398 |
| peak_rss_mib | 10.0179 | 10.0295 |
| work_rss_mib | 0.962963 | 1.25926 |
