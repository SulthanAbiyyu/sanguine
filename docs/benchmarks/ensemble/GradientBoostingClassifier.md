---
schema: sanguine-bench/v1
case: GradientBoostingClassifier
module: ensemble
features: ensemble.GradientBoostingClassifier
workload: 10000 rows, 20 columns, 3 classes, 300 trees, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 35179
heap_bytes_per_run: 346959247
---

# GradientBoostingClassifier

10000 rows, 20 columns, 3 classes, 300 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 289.573 | 285.264 | 353.105 | 1164.67 | 378.709 | 12921.1 | 3059.02 | 34.9062 | 26.6719 |
| sklearn | 5 | 11606.7 | 10621 | 19643.1 | 13097.8 | 96.994 | 71908.2 | 38454.5 | 156.422 | 0.859375 |
| sklearn_1t | 5 | 16623.4 | 11840.1 | 24670.2 | 17427.5 | 104.231 | 72126.8 | 39162 | 150.5 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 40.0821 | 57.4067 |
| cpu_ms | 11.2459 | 14.9634 |
| minstructions | 5.56519 | 5.58211 |
| peak_rss_mib | 4.4812 | 4.31155 |
| work_rss_mib | 0.0322203 | 0 |
