---
schema: sanguine-bench/v1
case: sparse_SGDClassifier
module: linear_model
features: linear_model.SGDClassifier
workload: 20000 rows, 5000 columns, 50 values a row, 5 classes, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 7.82e-14
max_rel_error: 2.13e-14
heap_allocs_per_run: 94
heap_bytes_per_run: 4911752
---

# sparse_SGDClassifier

20000 rows, 5000 columns, 50 values a row, 5 classes, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 30.0996 | 28.1716 | 33.5418 | 115.681 | 382.469 | 1747.19 | 433.514 | 51.3594 | 7.04688 |
| sklearn | 5 | 82.0377 | 81.1387 | 85.4809 | 74.0332 | 89.7039 | 1190.22 | 307.877 | 185.938 | 2.04688 |
| sklearn_1t | 5 | 83.2927 | 82.2827 | 86.8832 | 76.7312 | 91.2322 | 1190.31 | 316.594 | 185.953 | 2.17188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.72554 | 2.76723 |
| cpu_ms | 0.639979 | 0.663302 |
| minstructions | 0.681219 | 0.681272 |
| peak_rss_mib | 3.62032 | 3.62063 |
| work_rss_mib | 0.290466 | 0.308204 |
