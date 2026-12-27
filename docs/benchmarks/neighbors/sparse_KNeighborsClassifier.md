---
schema: sanguine-bench/v1
case: sparse_KNeighborsClassifier
module: neighbors
features: neighbors.KNeighborsClassifier
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8085
heap_bytes_per_run: 38902692
---

# sparse_KNeighborsClassifier

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 18 | 17.6284 | 14.7108 | 20.6607 | 142.099 | 809.159 | 1546.47 | 341.27 | 22.0781 | 11.6562 |
| sklearn | 5 | 305.201 | 288.416 | 361.023 | 267.915 | 84.723 | 1588.52 | 1088.11 | 690.312 | 549.922 |
| sklearn_1t | 5 | 307.316 | 300.878 | 334.827 | 271.495 | 87.2768 | 1593.51 | 1119.07 | 692.875 | 552.594 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.313 | 17.4331 |
| cpu_ms | 1.88541 | 1.9106 |
| minstructions | 1.02719 | 1.03042 |
| peak_rss_mib | 31.2668 | 31.3829 |
| work_rss_mib | 47.1783 | 47.4075 |
