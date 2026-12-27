---
schema: sanguine-bench/v1
case: sparse_SelfTrainingClassifier
module: semi_supervised
features: semi_supervised.SelfTrainingClassifier
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 20802
heap_bytes_per_run: 133624884
---

# sparse_SelfTrainingClassifier

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 21.5953 | 20.392 | 23.0546 | 21.5585 | 99.3652 | 303.046 | 64.962 | 48.9219 | 4.64062 |
| sklearn | 9 | 36.2796 | 35.823 | 37.1279 | 8.6041 | 23.5855 | 573.333 | 123.868 | 202.375 | 19.7188 |
| sklearn_1t | 9 | 34.3804 | 34.0227 | 35.0949 | 0 | 0 | 573.605 | 124.993 | 202.359 | 19.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.67998 | 1.59203 |
| cpu_ms | 0.399104 | 0 |
| minstructions | 1.8919 | 1.8928 |
| peak_rss_mib | 4.1367 | 4.13638 |
| work_rss_mib | 4.24916 | 4.22896 |
