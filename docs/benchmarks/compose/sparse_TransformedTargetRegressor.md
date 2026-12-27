---
schema: sanguine-bench/v1
case: sparse_TransformedTargetRegressor
module: compose
features: compose.TransformedTargetRegressor
workload: 10000 rows, 2000 columns, 40 values a row, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 7.96e-13
max_rel_error: 1.94e-14
heap_allocs_per_run: 275
heap_bytes_per_run: 7761144
---

# sparse_TransformedTargetRegressor

10000 rows, 2000 columns, 40 values a row, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 28 | 10.6701 | 10.5799 | 12.138 | 10.733 | 99.6098 | 336.969 | 43.0186 | 22.5156 | 0.5 |
| sklearn | 20 | 15.5139 | 15.459 | 16.3807 | 13.9919 | 89.7936 | 307.306 | 56.6479 | 159.719 | 2.10938 |
| sklearn_1t | 20 | 15.3814 | 15.3402 | 15.839 | 13.707 | 88.765 | 312.711 | 56.5554 | 159.922 | 2.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.45396 | 1.44155 |
| cpu_ms | 1.30364 | 1.27709 |
| minstructions | 0.911972 | 0.928011 |
| peak_rss_mib | 7.09368 | 7.10271 |
| work_rss_mib | 4.21875 | 4.625 |
