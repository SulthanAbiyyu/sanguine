---
schema: sanguine-bench/v1
case: KNeighborsClassifier
module: neighbors
features: neighbors.KNeighborsClassifier
workload: 20000 rows, 5 columns, 3 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 25191
heap_bytes_per_run: 9582940
---

# KNeighborsClassifier

20000 rows, 5 columns, 3 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 19.9741 | 19.4127 | 21.7807 | 148.432 | 739.386 | 1121.87 | 492.792 | 16.75 | 9.54688 |
| sklearn | 5 | 70.0896 | 69.9114 | 70.6903 | 59.8818 | 85.2668 | 1281.38 | 254.671 | 147.031 | 1.21875 |
| sklearn_1t | 5 | 70.2679 | 69.928 | 70.8125 | 56.754 | 80.722 | 1278.1 | 244.657 | 146.641 | 0.703125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.50902 | 3.51795 |
| cpu_ms | 0.403429 | 0.382356 |
| minstructions | 1.14218 | 1.13926 |
| peak_rss_mib | 8.77799 | 8.75466 |
| work_rss_mib | 0.12766 | 0.0736498 |
