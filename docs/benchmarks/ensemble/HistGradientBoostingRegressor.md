---
schema: sanguine-bench/v1
case: HistGradientBoostingRegressor
module: ensemble
features: ensemble.HistGradientBoostingRegressor
workload: 100000 rows, 20 columns, 100 trees with 31 leaves, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 25469
heap_bytes_per_run: 82144932
---

# HistGradientBoostingRegressor

100000 rows, 20 columns, 100 trees with 31 leaves, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 221.472 | 217.101 | 223.169 | 774.801 | 351.101 | 8769.75 | 2491.92 | 73.7812 | 49.5312 |
| sklearn | 5 | 596.756 | 586.032 | 801.336 | 4745.79 | 727.468 | 46323.7 | 14186.8 | 186.094 | 31.9062 |
| sklearn_1t | 5 | 570.786 | 559.217 | 623.66 | 584.101 | 99.5061 | 7753.45 | 2143.12 | 180.297 | 25.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.6945 | 2.57723 |
| cpu_ms | 6.12518 | 0.753872 |
| minstructions | 5.28222 | 0.884114 |
| peak_rss_mib | 2.52224 | 2.44367 |
| work_rss_mib | 0.644164 | 0.522397 |
