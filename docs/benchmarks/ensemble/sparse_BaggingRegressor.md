---
schema: sanguine-bench/v1
case: sparse_BaggingRegressor
module: ensemble
features: ensemble.BaggingRegressor
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 40391
heap_bytes_per_run: 442198704
---

# sparse_BaggingRegressor

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 1338.86 | 1337.26 | 1370.36 | 2717.21 | 202.01 | 40230.9 | 9682.58 | 38.0625 | 23.7188 |
| sklearn | 5 | 4749.09 | 4726.83 | 4794.62 | 4735.95 | 99.7082 | 44691.2 | 19111.9 | 148.859 | 1.92188 |
| sklearn_1t | 5 | 4732.36 | 4716.43 | 4759.43 | 4724.6 | 99.7321 | 44691 | 19067.9 | 149.047 | 2.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.5471 | 3.53461 |
| cpu_ms | 1.74295 | 1.73877 |
| minstructions | 1.11087 | 1.11086 |
| peak_rss_mib | 3.91092 | 3.91585 |
| work_rss_mib | 0.0810277 | 0.0955204 |
