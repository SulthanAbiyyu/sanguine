---
schema: sanguine-bench/v1
case: RidgeClassifier
module: linear_model
features: linear_model.RidgeClassifier
workload: 20000 rows, 50 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 81
heap_bytes_per_run: 3177880
---

# RidgeClassifier

20000 rows, 50 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 164 | 1.83081 | 1.80767 | 1.88871 | 1.83921 | 100.026 | 47.2074 | 6.57189 | 22.0625 | 7.8125 |
| sklearn | 71 | 4.19321 | 4.06313 | 4.51475 | 3.37861 | 79.8577 | 62.5698 | 14.6671 | 163.797 | 16.125 |
| sklearn_1t | 72 | 4.17277 | 4.01567 | 4.49871 | 3.45026 | 81.964 | 62.5053 | 14.911 | 163.172 | 15.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.29035 | 2.27919 |
| cpu_ms | 1.83699 | 1.87595 |
| minstructions | 1.32542 | 1.32406 |
| peak_rss_mib | 7.42422 | 7.39589 |
| work_rss_mib | 2.064 | 1.992 |
