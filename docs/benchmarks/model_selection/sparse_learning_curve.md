---
schema: sanguine-bench/v1
case: sparse_learning_curve
module: model_selection
features: model_selection.learning_curve
workload: 5000 rows, 500 columns, 20 values a row, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.1e-12
max_rel_error: 1.1e-12
heap_allocs_per_run: 4889
heap_bytes_per_run: 35798088
---

# sparse_learning_curve

5000 rows, 500 columns, 20 values a row, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 22.9469 | 21.9011 | 24.8222 | 22.7937 | 99.2407 | 719.481 | 88.4813 | 13.5312 | 3.67188 |
| sklearn | 6 | 54.4543 | 53.7894 | 55.2505 | 46.1231 | 84.8083 | 964.544 | 181.758 | 141.703 | 1.14062 |
| sklearn_1t | 6 | 54.7769 | 54.6045 | 55.1954 | 45.3541 | 82.7571 | 936.251 | 177.5 | 141.844 | 1.21875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.37306 | 2.38712 |
| cpu_ms | 2.0235 | 1.98976 |
| minstructions | 1.34061 | 1.30129 |
| peak_rss_mib | 10.4723 | 10.4827 |
| work_rss_mib | 0.310638 | 0.331915 |
