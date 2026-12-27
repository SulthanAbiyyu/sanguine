---
schema: sanguine-bench/v1
case: sparse_RidgeClassifier
module: linear_model
features: linear_model.RidgeClassifier
workload: 10000 rows, 2000 columns, 40 values a row, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 2.89e-15
max_rel_error: 2.46e-15
heap_allocs_per_run: 540
heap_bytes_per_run: 11145384
---

# sparse_RidgeClassifier

10000 rows, 2000 columns, 40 values a row, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 37.8659 | 37.4418 | 41.5731 | 38.2559 | 99.4342 | 965.052 | 151.174 | 23.3594 | 1.39062 |
| sklearn | 6 | 58.4242 | 58.0582 | 58.8683 | 49.22 | 84.2104 | 1126.91 | 202.609 | 160.812 | 5.15625 |
| sklearn_1t | 6 | 58.5358 | 58.2313 | 59.1425 | 49.3021 | 84.1419 | 1124.98 | 201.731 | 160.844 | 4.59375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.54292 | 1.54587 |
| cpu_ms | 1.2866 | 1.28875 |
| minstructions | 1.16772 | 1.16572 |
| peak_rss_mib | 6.88428 | 6.88562 |
| work_rss_mib | 3.70787 | 3.30337 |
