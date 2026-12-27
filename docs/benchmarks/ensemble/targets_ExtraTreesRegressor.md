---
schema: sanguine-bench/v1
case: targets_ExtraTreesRegressor
module: ensemble
features: ensemble.ExtraTreesRegressor
workload: 10000 rows, 20 columns, 3 targets, 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 15132
heap_bytes_per_run: 65433152
---

# targets_ExtraTreesRegressor

10000 rows, 20 columns, 3 targets, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 488.707 | 485.77 | 501.08 | 4416.24 | 896.753 | 49179.5 | 14000.3 | 299.938 | 291.391 |
| sklearn | 5 | 2767.28 | 2754.75 | 2793.31 | 2768.18 | 99.9852 | 28775.1 | 11169.8 | 498.5 | 358.719 |
| sklearn_1t | 5 | 2784.53 | 2752.6 | 2823.41 | 2770.62 | 99.5378 | 28774.2 | 11174.5 | 499.531 | 359.891 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.66246 | 5.69776 |
| cpu_ms | 0.626818 | 0.627371 |
| minstructions | 0.585103 | 0.585085 |
| peak_rss_mib | 1.66201 | 1.66545 |
| work_rss_mib | 1.23106 | 1.23508 |
