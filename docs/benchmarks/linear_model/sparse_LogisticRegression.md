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
| sanguine | 5 | 634.612 | 633.359 | 639.086 | 635.051 | 99.9505 | 15056.6 | 2562.48 | 55 | 10.6719 |
| sklearn | 5 | 1843.49 | 1842.2 | 1862.66 | 1837.58 | 99.4751 | 29566.3 | 7386.61 | 189.172 | 5.25 |
| sklearn_1t | 5 | 1841.44 | 1837.76 | 1856.69 | 1838.85 | 99.7461 | 29591.6 | 7387.75 | 189.922 | 6.10938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.9049 | 2.90168 |
| cpu_ms | 2.89359 | 2.89559 |
| minstructions | 1.96367 | 1.96535 |
| peak_rss_mib | 3.43949 | 3.45312 |
| work_rss_mib | 0.491947 | 0.572474 |
