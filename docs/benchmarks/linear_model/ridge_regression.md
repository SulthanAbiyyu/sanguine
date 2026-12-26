---
schema: sanguine-bench/v1
case: ridge_regression
module: linear_model
features: linear_model.ridge_regression
workload: 20000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.82e-14
max_rel_error: 9.54e-15
heap_allocs_per_run: 14
heap_bytes_per_run: 207272
---

# ridge_regression

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 830 | 0.358396 | 0.356209 | 0.3785 | 0.361031 | 99.7798 | 5.99728 | 1.42303 | 14.5 | 0.4375 |
| sklearn | 605 | 0.492875 | 0.485917 | 0.513083 | 0.376221 | 75.8458 | 7.64086 | 1.6117 | 147.812 | 0.046875 |
| sklearn_1t | 579 | 0.509209 | 0.497708 | 0.564959 | 0.429436 | 82.9129 | 7.46593 | 1.79484 | 147.703 | 0.171875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.37522 | 1.4208 |
| cpu_ms | 1.04207 | 1.18947 |
| minstructions | 1.27405 | 1.24489 |
| peak_rss_mib | 10.194 | 10.1864 |
| work_rss_mib | 0.107143 | 0.392857 |
