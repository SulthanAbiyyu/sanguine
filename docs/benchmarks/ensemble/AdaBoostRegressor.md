---
schema: sanguine-bench/v1
case: AdaBoostRegressor
module: ensemble
features: ensemble.AdaBoostRegressor
workload: 20000 rows, 20 columns, 50 trees of depth 3, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 104351
heap_bytes_per_run: 334631524
---

# AdaBoostRegressor

20000 rows, 20 columns, 50 trees of depth 3, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 120.492 | 100.07 | 129.649 | 305.665 | 261.557 | 2790.82 | 827.804 | 29.0781 | 18.9688 |
| sklearn | 5 | 1100.48 | 1069.77 | 1211.41 | 1024.04 | 91.3009 | 6497.11 | 3503.72 | 172.344 | 14.8281 |
| sklearn_1t | 5 | 1024.64 | 1001.9 | 1076.91 | 1008.88 | 97.7674 | 6498.71 | 3531.82 | 170.578 | 12.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.13317 | 8.5038 |
| cpu_ms | 3.3502 | 3.3006 |
| minstructions | 2.32803 | 2.3286 |
| peak_rss_mib | 5.92692 | 5.8662 |
| work_rss_mib | 0.781713 | 0.682043 |
