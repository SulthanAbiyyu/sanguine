---
schema: sanguine-bench/v1
case: sparse_RidgeClassifierCV
module: linear_model
features: linear_model.RidgeClassifierCV
workload: 10000 rows, 300 columns, 20 values a row, 3 penalties, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 4.11e-15
max_rel_error: 4.11e-15
heap_allocs_per_run: 502
heap_bytes_per_run: 25254984
---

# sparse_RidgeClassifierCV

10000 rows, 300 columns, 20 values a row, 3 penalties, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.2608 | 12.1912 | 12.3374 | 12.2673 | 100.038 | 246.145 | 48.882 | 18.3906 | 4.0625 |
| sklearn | 7 | 44.543 | 43.641 | 46.8166 | 40.4779 | 90.8526 | 548.383 | 167.057 | 175.484 | 27.4219 |
| sklearn_1t | 7 | 44.8308 | 44.3877 | 45.3873 | 40.4815 | 90.2734 | 547.556 | 166.851 | 175 | 26.9844 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.63295 | 3.65642 |
| cpu_ms | 3.29964 | 3.29994 |
| minstructions | 2.22789 | 2.22453 |
| peak_rss_mib | 9.54206 | 9.51572 |
| work_rss_mib | 6.75 | 6.64231 |
