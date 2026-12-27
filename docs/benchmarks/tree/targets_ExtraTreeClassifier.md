---
schema: sanguine-bench/v1
case: targets_ExtraTreeClassifier
module: tree
features: tree.ExtraTreeClassifier
workload: 50000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, fully grown, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 333
heap_bytes_per_run: 48034196
---

# targets_ExtraTreeClassifier

50000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, fully grown, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 44.6155 | 44.3753 | 45.4181 | 52.7465 | 117.973 | 919.219 | 205.064 | 44.5156 | 27.2188 |
| sklearn | 6 | 59.2605 | 59.0869 | 59.5469 | 56.8733 | 95.9737 | 658.407 | 232.968 | 269.031 | 119.953 |
| sklearn_1t | 6 | 59.0081 | 58.745 | 59.2575 | 55.6706 | 94.3668 | 677.106 | 234.256 | 269.156 | 120.094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.32825 | 1.32259 |
| cpu_ms | 1.07824 | 1.05544 |
| minstructions | 0.716268 | 0.73661 |
| peak_rss_mib | 6.04352 | 6.04633 |
| work_rss_mib | 4.407 | 4.41217 |
