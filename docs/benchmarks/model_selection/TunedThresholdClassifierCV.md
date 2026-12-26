---
schema: sanguine-bench/v1
case: TunedThresholdClassifierCV
module: model_selection
features: model_selection.TunedThresholdClassifierCV
workload: 20000 rows, 20 columns, 2 classes, ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.33e-15
max_rel_error: 1.33e-15
heap_allocs_per_run: 9347
heap_bytes_per_run: 59309610
---

# TunedThresholdClassifierCV

20000 rows, 20 columns, 2 classes, ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 27 | 11.2175 | 11.1382 | 11.281 | 11.2145 | 99.9177 | 228.197 | 43.8187 | 16.3125 | 6.57812 |
| sklearn | 5 | 357.829 | 354.284 | 361.092 | 348.438 | 97.4224 | 7847.49 | 1394.9 | 152.734 | 9.39062 |
| sklearn_1t | 5 | 347.964 | 347.386 | 369.616 | 343.31 | 97.4931 | 7845.81 | 1391.4 | 152.766 | 9.48438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 31.8992 | 31.0197 |
| cpu_ms | 31.0703 | 30.613 |
| minstructions | 34.389 | 34.3817 |
| peak_rss_mib | 9.36303 | 9.36494 |
| work_rss_mib | 1.42755 | 1.44181 |
