---
schema: sanguine-bench/v1
case: targets_RandomForestClassifier
module: ensemble
features: ensemble.RandomForestClassifier
workload: 10000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 23305
heap_bytes_per_run: 62312748
---

# targets_RandomForestClassifier

10000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 156.575 | 151.236 | 161.563 | 1430.09 | 910.542 | 17124.6 | 4696.36 | 112.891 | 104.344 |
| sklearn | 5 | 2345.78 | 2310.13 | 2363.97 | 2323.37 | 99.3111 | 23016.6 | 9368.8 | 230.656 | 90.9219 |
| sklearn_1t | 5 | 2368.55 | 2317.12 | 2417.51 | 2358.14 | 99.4896 | 23068.1 | 9442.46 | 230.609 | 90.7812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.9818 | 15.1272 |
| cpu_ms | 1.62463 | 1.64894 |
| minstructions | 1.34406 | 1.34707 |
| peak_rss_mib | 2.04318 | 2.04277 |
| work_rss_mib | 0.871369 | 0.870021 |
