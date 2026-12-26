---
schema: sanguine-bench/v1
case: RandomForestClassifier
module: ensemble
features: ensemble.RandomForestClassifier
workload: 10000 rows, 20 columns, 3 classes, 100 trees, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16025
heap_bytes_per_run: 60186680
---

# RandomForestClassifier

10000 rows, 20 columns, 3 classes, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 84.9509 | 78.9233 | 112.591 | 746.278 | 842.588 | 8922.95 | 2386.01 | 81.4688 | 73.1719 |
| sklearn | 5 | 2093.95 | 2051.9 | 2344.56 | 2099.25 | 98.2731 | 17272.2 | 8348.76 | 192.484 | 37.2812 |
| sklearn_1t | 5 | 2102.92 | 2075.19 | 2108.47 | 2088.72 | 99.666 | 17265.4 | 8387.85 | 190.438 | 35.5312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 24.649 | 24.7545 |
| cpu_ms | 2.81296 | 2.79885 |
| minstructions | 1.9357 | 1.93494 |
| peak_rss_mib | 2.36268 | 2.33755 |
| work_rss_mib | 0.509502 | 0.485586 |
