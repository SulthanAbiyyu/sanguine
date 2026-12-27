---
schema: sanguine-bench/v1
case: sparse_validation_curve
module: model_selection
features: model_selection.validation_curve
workload: 5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 3344
heap_bytes_per_run: 32500528
---

# sparse_validation_curve

5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 28.5243 | 28.4327 | 31.922 | 28.9762 | 99.568 | 954.62 | 114.943 | 12.0938 | 2.21875 |
| sklearn | 6 | 56.3118 | 56.072 | 57.0532 | 51.1464 | 90.5718 | 1064.38 | 204.808 | 141.5 | 0.765625 |
| sklearn_1t | 6 | 55.9934 | 55.6756 | 56.3523 | 51.0024 | 91.0787 | 1093.44 | 203.438 | 141.625 | 0.984375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.97417 | 1.96301 |
| cpu_ms | 1.76512 | 1.76015 |
| minstructions | 1.11498 | 1.14542 |
| peak_rss_mib | 11.7003 | 11.7106 |
| work_rss_mib | 0.34507 | 0.443662 |
