---
schema: sanguine-bench/v1
case: sparse_RANSACRegressor
module: linear_model
features: linear_model.RANSACRegressor
workload: 5000 rows, 200 columns, 20 values a row, 10 trials
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.001
max_abs_error: 7.31e-05
max_rel_error: 4.19e-05
heap_allocs_per_run: 5627
heap_bytes_per_run: 9043792
---

# sparse_RANSACRegressor

5000 rows, 200 columns, 20 values a row, 10 trials

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 54 | 5.59912 | 5.53729 | 6.06412 | 5.72495 | 99.7538 | 196.459 | 22.825 | 15.8594 | 6.0625 |
| sklearn | 10 | 33.1739 | 32.4184 | 33.9691 | 29.6818 | 89.4185 | 566.706 | 123.25 | 140.547 | 0.796875 |
| sklearn_1t | 9 | 33.5299 | 32.5694 | 33.8091 | 28.0794 | 84.0785 | 563.983 | 117.829 | 140.422 | 0.59375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.92484 | 5.98842 |
| cpu_ms | 5.18465 | 4.90475 |
| minstructions | 2.8846 | 2.87073 |
| peak_rss_mib | 8.86207 | 8.85419 |
| work_rss_mib | 0.131443 | 0.0979381 |
