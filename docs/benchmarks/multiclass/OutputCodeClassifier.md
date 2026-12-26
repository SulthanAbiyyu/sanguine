---
schema: sanguine-bench/v1
case: OutputCodeClassifier
module: multiclass
features: multiclass.OutputCodeClassifier
workload: 5000 rows, 20 columns, 6 classes, LogisticRegression
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 10245
heap_bytes_per_run: 14421536
---

# OutputCodeClassifier

5000 rows, 20 columns, 6 classes, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 45 | 6.62742 | 6.573 | 7.41304 | 6.69787 | 99.7251 | 184.205 | 26.2007 | 9.48438 | 2.21875 |
| sklearn | 14 | 22.601 | 22.184 | 23.3051 | 239.04 | 1053.26 | 3341.7 | 754.728 | 153.266 | 2.23438 |
| sklearn_1t | 14 | 22.0829 | 21.7022 | 22.7119 | 19.4899 | 88.1598 | 338.785 | 74.4904 | 152.391 | 1.60938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.41022 | 3.33206 |
| cpu_ms | 35.689 | 2.90987 |
| minstructions | 18.1412 | 1.83917 |
| peak_rss_mib | 16.1598 | 16.0675 |
| work_rss_mib | 1.00704 | 0.725352 |
