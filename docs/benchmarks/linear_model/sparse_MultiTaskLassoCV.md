---
schema: sanguine-bench/v1
case: sparse_MultiTaskLassoCV
module: linear_model
features: linear_model.MultiTaskLassoCV
workload: 3000 rows, 1000 columns, 30 values a row, 2 targets, 5 splits, 20 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 3.96e-06
max_rel_error: 2.47e-06
heap_allocs_per_run: 1469
heap_bytes_per_run: 24217976
---

# sparse_MultiTaskLassoCV

3000 rows, 1000 columns, 30 values a row, 2 targets, 5 splits, 20 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 562.233 | 560.342 | 578.931 | 564.469 | 99.884 | 17445.1 | 2266.53 | 12.0312 | 2.48438 |
| sklearn | 5 | 1143.75 | 1142.04 | 1144.66 | 1138.08 | 99.514 | 19877.7 | 4592.11 | 140.219 | 0.71875 |
| sklearn_1t | 5 | 1145.08 | 1144.33 | 1148.9 | 1141.79 | 99.6606 | 19878.6 | 4602.59 | 140.281 | 0.953125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.0343 | 2.03667 |
| cpu_ms | 2.0162 | 2.02277 |
| minstructions | 1.13944 | 1.1395 |
| peak_rss_mib | 11.6545 | 11.6597 |
| work_rss_mib | 0.289308 | 0.383648 |
