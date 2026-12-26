---
schema: sanguine-bench/v1
case: FrozenEstimator
module: frozen
features: frozen.FrozenEstimator
workload: A fitted scaler, 100000 rows, 10 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.84e-14
max_rel_error: 1.34e-14
heap_allocs_per_run: 2
heap_bytes_per_run: 8000112
---

# FrozenEstimator

A fitted scaler, 100000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 520 | 0.574521 | 0.569791 | 0.59375 | 0.577614 | 100.025 | 20.7335 | 2.33193 | 29.6719 | 15.5312 |
| sklearn | 289 | 1.033 | 1.00017 | 1.07975 | 0.793417 | 76.3521 | 23.1377 | 3.51384 | 177.047 | 7.57812 |
| sklearn_1t | 287 | 1.03921 | 1.00612 | 1.07708 | 0.80384 | 76.9223 | 23.2508 | 3.54626 | 177.172 | 7.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.79802 | 1.80883 |
| cpu_ms | 1.37361 | 1.39166 |
| minstructions | 1.11596 | 1.12141 |
| peak_rss_mib | 5.96682 | 5.97104 |
| work_rss_mib | 0.487928 | 0.507042 |
