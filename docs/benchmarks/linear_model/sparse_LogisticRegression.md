---
schema: sanguine-bench/v1
case: sparse_LogisticRegression
module: linear_model
features: linear_model.LogisticRegression
workload: 20000 rows, 5000 columns, 50 values a row, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 1.42e-06
max_rel_error: 1.42e-06
heap_allocs_per_run: 61500
heap_bytes_per_run: 716769812
---

# sparse_LogisticRegression

20000 rows, 5000 columns, 50 values a row, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 1209.65 | 1209.35 | 1317.82 | 1240.05 | 100.208 | 21773.2 | 3157.05 | 55.6406 | 11.2969 |
| sklearn | 5 | 2755.15 | 2729.67 | 2820.21 | 2677.11 | 96.8098 | 29594.4 | 7405.42 | 188.016 | 5.84375 |
| sklearn_1t | 5 | 2717.29 | 1956.55 | 2834.17 | 2592.75 | 99.9738 | 29599.5 | 7431.24 | 190.516 | 8.39062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.27765 | 2.24635 |
| cpu_ms | 2.15888 | 2.09085 |
| minstructions | 1.35921 | 1.35945 |
| peak_rss_mib | 3.37911 | 3.42404 |
| work_rss_mib | 0.517289 | 0.742739 |
