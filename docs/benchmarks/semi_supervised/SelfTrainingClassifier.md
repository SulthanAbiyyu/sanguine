---
schema: sanguine-bench/v1
case: SelfTrainingClassifier
module: semi_supervised
features: semi_supervised.SelfTrainingClassifier
workload: 20000 rows, 20 columns, 3 classes, LogisticRegression
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16340
heap_bytes_per_run: 259370956
---

# SelfTrainingClassifier

20000 rows, 20 columns, 3 classes, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 91.1635 | 90.8792 | 92.3638 | 92.0902 | 100.775 | 1384.28 | 318.15 | 95.0156 | 85.125 |
| sklearn | 5 | 233.928 | 233.432 | 234.516 | 227.56 | 97.2948 | 4974.67 | 913.922 | 158.016 | 0.8125 |
| sklearn_1t | 5 | 233.156 | 232.337 | 234.44 | 223.388 | 95.735 | 4959.86 | 901.305 | 157.781 | 0.546875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.56603 | 2.55755 |
| cpu_ms | 2.47106 | 2.42575 |
| minstructions | 3.5937 | 3.583 |
| peak_rss_mib | 1.66305 | 1.66058 |
| work_rss_mib | 0.00954479 | 0.00642438 |
