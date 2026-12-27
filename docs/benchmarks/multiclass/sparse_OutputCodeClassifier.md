---
schema: sanguine-bench/v1
case: sparse_OutputCodeClassifier
module: multiclass
features: multiclass.OutputCodeClassifier
workload: 5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 17894
heap_bytes_per_run: 90368848
---

# sparse_OutputCodeClassifier

5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 32.421 | 32.2776 | 36.4807 | 32.8329 | 99.538 | 944.028 | 130.701 | 13.4531 | 1.10938 |
| sklearn | 5 | 90.2936 | 89.217 | 93.8718 | 833.345 | 916.885 | 12013.3 | 2634.72 | 147.141 | 2.4375 |
| sklearn_1t | 5 | 87.4553 | 87.0162 | 88.056 | 81.336 | 92.9932 | 1600.96 | 315.492 | 146.578 | 1.79688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.78503 | 2.69749 |
| cpu_ms | 25.3814 | 2.47727 |
| minstructions | 12.7255 | 1.69589 |
| peak_rss_mib | 10.9373 | 10.8955 |
| work_rss_mib | 2.19718 | 1.61972 |
