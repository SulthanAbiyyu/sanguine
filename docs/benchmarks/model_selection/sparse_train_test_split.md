---
schema: sanguine-bench/v1
case: sparse_train_test_split
module: model_selection
features: model_selection.train_test_split
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 52
heap_bytes_per_run: 19403464
---

# sparse_train_test_split

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 242 | 1.20587 | 1.09967 | 1.36413 | 1.23875 | 99.88 | 9.02725 | 4.83832 | 54.4531 | 10.0781 |
| sklearn | 387 | 0.764958 | 0.757541 | 0.787959 | 0.586706 | 75.6514 | 10.1702 | 2.85476 | 191.281 | 7.67188 |
| sklearn_1t | 384 | 0.768709 | 0.750708 | 0.859084 | 0.607639 | 77.6551 | 10.0856 | 2.92653 | 191.297 | 7.60938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.634359 | 0.637469 |
| cpu_ms | 0.473626 | 0.490525 |
| minstructions | 1.12661 | 1.11724 |
| peak_rss_mib | 3.51277 | 3.51306 |
| work_rss_mib | 0.76124 | 0.755039 |
