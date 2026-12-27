---
schema: sanguine-bench/v1
case: sparse_OneClassSVM
module: svm
features: svm.OneClassSVM
workload: 1000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 6.06e-08
max_rel_error: 6.06e-08
heap_allocs_per_run: 1154
heap_bytes_per_run: 25140864
---

# sparse_OneClassSVM

1000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 101 | 2.96508 | 2.76892 | 3.16175 | 5.38657 | 180.38 | 70.0658 | 16.5868 | 18.8125 | 10.5625 |
| sklearn | 5 | 123.406 | 121.212 | 125.399 | 118.667 | 96.42 | 813.248 | 475.443 | 140.922 | 3.04688 |
| sklearn_1t | 5 | 121.056 | 121.002 | 121.574 | 98.6158 | 81.3551 | 845.194 | 476.452 | 140.906 | 3.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 41.6196 | 40.8273 |
| cpu_ms | 22.0303 | 18.3077 |
| minstructions | 11.6069 | 12.0629 |
| peak_rss_mib | 7.49086 | 7.49003 |
| work_rss_mib | 0.288462 | 0.295858 |
