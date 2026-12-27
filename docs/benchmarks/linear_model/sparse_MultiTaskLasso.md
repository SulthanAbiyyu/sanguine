---
schema: sanguine-bench/v1
case: sparse_MultiTaskLasso
module: linear_model
features: linear_model.MultiTaskLasso
workload: 3000 rows, 1000 columns, 30 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 2.79e-07
max_rel_error: 2.34e-07
heap_allocs_per_run: 123
heap_bytes_per_run: 2097960
---

# sparse_MultiTaskLasso

3000 rows, 1000 columns, 30 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.0749 | 18.954 | 21.5598 | 19.2941 | 99.593 | 589.025 | 76.7913 | 10.2031 | 0.671875 |
| sklearn | 11 | 28.316 | 28.2302 | 29.8328 | 25.1138 | 88.1351 | 528.051 | 105.623 | 139.891 | 0.484375 |
| sklearn_1t | 11 | 28.306 | 28.2178 | 28.446 | 24.4268 | 86.263 | 514.52 | 102.167 | 139.891 | 0.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.48446 | 1.48394 |
| cpu_ms | 1.30163 | 1.26602 |
| minstructions | 0.896483 | 0.873511 |
| peak_rss_mib | 13.7106 | 13.7106 |
| work_rss_mib | 0.72093 | 0.651163 |
