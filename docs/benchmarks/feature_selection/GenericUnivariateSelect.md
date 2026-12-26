---
schema: sanguine-bench/v1
case: GenericUnivariateSelect
module: feature_selection
features: feature_selection.GenericUnivariateSelect
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 47
heap_bytes_per_run: 103420
---

# GenericUnivariateSelect

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 459 | 0.656166 | 0.589625 | 0.671792 | 1.37138 | 209.785 | 37.0021 | 4.51249 | 23 | 1.0625 |
| sklearn | 67 | 4.39121 | 4.23954 | 5.03325 | 4.40519 | 97.5275 | 57.631 | 16.1336 | 201.062 | 34.875 |
| sklearn_1t | 69 | 4.38929 | 4.24967 | 4.55304 | 3.35647 | 76.1674 | 57.0325 | 14.8764 | 200.891 | 34.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.69222 | 6.6893 |
| cpu_ms | 3.21224 | 2.44752 |
| minstructions | 1.55751 | 1.54133 |
| peak_rss_mib | 8.74185 | 8.73438 |
| work_rss_mib | 32.8235 | 32.7647 |
