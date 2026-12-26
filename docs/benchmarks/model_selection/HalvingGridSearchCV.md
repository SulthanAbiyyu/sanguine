---
schema: sanguine-bench/v1
case: HalvingGridSearchCV
module: model_selection
features: model_selection.HalvingGridSearchCV
workload: 20000 rows, 20 columns, 5 splits, ridge with 9 settings
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2481
heap_bytes_per_run: 43949512
---

# HalvingGridSearchCV

20000 rows, 20 columns, 5 splits, ridge with 9 settings

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 36 | 8.51394 | 8.45588 | 8.71033 | 8.53838 | 100.101 | 198.033 | 30.3278 | 14.4375 | 4.92188 |
| sklearn | 6 | 55.9443 | 55.4973 | 56.3028 | 51.4939 | 92.0484 | 851.349 | 209.107 | 153.016 | 9.92188 |
| sklearn_1t | 6 | 55.6948 | 55.2362 | 56.0453 | 48.4351 | 86.9819 | 861.908 | 202.467 | 152.641 | 9.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.57091 | 6.5416 |
| cpu_ms | 6.03087 | 5.67264 |
| minstructions | 4.29902 | 4.35234 |
| peak_rss_mib | 10.5985 | 10.5725 |
| work_rss_mib | 2.01587 | 1.86032 |
