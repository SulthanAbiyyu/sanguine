---
schema: sanguine-bench/v1
case: sparse_lasso_path
module: linear_model
features: linear_model.lasso_path
workload: 10000 rows, 300 columns, 20 values a row, 100 penalties, tolerance 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 1.19e-07
max_rel_error: 5.96e-08
heap_allocs_per_run: 144
heap_bytes_per_run: 2051208
---

# sparse_lasso_path

10000 rows, 300 columns, 20 values a row, 100 penalties, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 280.312 | 280.108 | 290.251 | 283.729 | 100.202 | 7698.7 | 1129.96 | 14.8281 | 0.421875 |
| sklearn | 5 | 5956.85 | 5935.82 | 5975.19 | 5945.28 | 99.8095 | 65342.1 | 23920.9 | 148.641 | 0.46875 |
| sklearn_1t | 5 | 5955.02 | 5935.26 | 5959.63 | 5938.61 | 99.8368 | 65331 | 23910.6 | 148.672 | 0.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 21.2508 | 21.2443 |
| cpu_ms | 20.9541 | 20.9306 |
| minstructions | 8.48742 | 8.48599 |
| peak_rss_mib | 10.0242 | 10.0263 |
| work_rss_mib | 1.11111 | 1.48148 |
