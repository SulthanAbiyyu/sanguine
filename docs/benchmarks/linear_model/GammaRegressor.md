---
schema: sanguine-bench/v1
case: GammaRegressor
module: linear_model
features: linear_model.GammaRegressor
workload: 20000 rows, 20 columns, tolerance 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 4.13e-09
max_rel_error: 4.13e-09
heap_allocs_per_run: 364
heap_bytes_per_run: 1319864
---

# GammaRegressor

20000 rows, 20 columns, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 294 | 1.0184 | 1.00408 | 1.04333 | 1.02085 | 99.996 | 29.4146 | 4.07783 | 11.1875 | 1.14062 |
| sklearn | 211 | 1.2775 | 1.22371 | 2.30617 | 16.1617 | 1133.33 | 220.313 | 51.8696 | 140.266 | 1.59375 |
| sklearn_1t | 213 | 1.40642 | 1.37704 | 1.46567 | 1.20722 | 85.3383 | 20.232 | 4.90067 | 139.297 | 0.546875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.25442 | 1.38101 |
| cpu_ms | 15.8316 | 1.18257 |
| minstructions | 7.48992 | 0.687822 |
| peak_rss_mib | 12.5377 | 12.4511 |
| work_rss_mib | 1.39726 | 0.479452 |
