---
schema: sanguine-bench/v1
case: sparse_ExtraTreesClassifier
module: ensemble
features: ensemble.ExtraTreesClassifier
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 597
heap_bytes_per_run: 83013732
---

# sparse_ExtraTreesClassifier

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 681.911 | 568.476 | 932.411 | 4851.56 | 681.321 | 37563.3 | 10080.2 | 143.641 | 105.453 |
| sklearn | 5 | 3457.9 | 3238.9 | 4538.39 | 3583.29 | 96.4769 | 34353.3 | 11057.8 | 253.453 | 80.0156 |
| sklearn_1t | 5 | 3242.17 | 2856.15 | 3401.79 | 3087.11 | 97.5723 | 34339.5 | 10998.7 | 254.938 | 81.4062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.07089 | 4.75454 |
| cpu_ms | 0.738585 | 0.636313 |
| minstructions | 0.914544 | 0.914179 |
| peak_rss_mib | 1.76449 | 1.77483 |
| work_rss_mib | 0.758779 | 0.771966 |
