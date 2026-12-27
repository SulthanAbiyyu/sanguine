---
schema: sanguine-bench/v1
case: sparse_MultiTaskElasticNetCV
module: linear_model
features: linear_model.MultiTaskElasticNetCV
workload: 3000 rows, 1000 columns, 30 values a row, 2 targets, 5 splits, 20 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 2.79e-06
max_rel_error: 2.79e-06
heap_allocs_per_run: 1467
heap_bytes_per_run: 24201936
---

# sparse_MultiTaskElasticNetCV

3000 rows, 1000 columns, 30 values a row, 2 targets, 5 splits, 20 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 289.264 | 288.495 | 290.42 | 290.37 | 100.355 | 8995.57 | 1168.12 | 11.9688 | 2.42188 |
| sklearn | 5 | 567.58 | 566.526 | 585.141 | 561.916 | 98.4407 | 9960.77 | 2267.91 | 140.281 | 0.984375 |
| sklearn_1t | 5 | 566.833 | 566.386 | 567.564 | 560.911 | 98.9438 | 9971.3 | 2268.44 | 140.266 | 0.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.96215 | 1.95957 |
| cpu_ms | 1.93517 | 1.93171 |
| minstructions | 1.1073 | 1.10847 |
| peak_rss_mib | 11.7206 | 11.7193 |
| work_rss_mib | 0.406452 | 0.335484 |
