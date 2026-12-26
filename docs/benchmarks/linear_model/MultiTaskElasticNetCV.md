---
schema: sanguine-bench/v1
case: MultiTaskElasticNetCV
module: linear_model
features: linear_model.MultiTaskElasticNetCV
workload: 5000 rows, 20 columns, 3 targets, 5 splits, 100 penalties, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 4.2e-11
max_rel_error: 2.97e-11
heap_allocs_per_run: 6939
heap_bytes_per_run: 7603840
---

# MultiTaskElasticNetCV

5000 rows, 20 columns, 3 targets, 5 splits, 100 penalties, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 118 | 2.5494 | 2.51987 | 2.5975 | 2.55205 | 99.9603 | 64.4185 | 9.68427 | 8.54688 | 1.23438 |
| sklearn | 6 | 58.4537 | 58.2559 | 58.6673 | 52.0011 | 88.9512 | 540.118 | 206.977 | 146.562 | 6.20312 |
| sklearn_1t | 6 | 58.6712 | 58.4487 | 58.7627 | 53.4844 | 91.1853 | 539.928 | 209.673 | 146.328 | 6.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 22.9285 | 23.0138 |
| cpu_ms | 20.3762 | 20.9574 |
| minstructions | 8.38451 | 8.38157 |
| peak_rss_mib | 17.1481 | 17.1207 |
| work_rss_mib | 5.02532 | 4.88608 |
