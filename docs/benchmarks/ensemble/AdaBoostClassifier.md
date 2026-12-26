---
schema: sanguine-bench/v1
case: AdaBoostClassifier
module: ensemble
features: ensemble.AdaBoostClassifier
workload: 20000 rows, 20 columns, 3 classes, 50 trees with one question, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.64e-14
max_rel_error: 1.64e-14
heap_allocs_per_run: 25208
heap_bytes_per_run: 554659792
---

# AdaBoostClassifier

20000 rows, 20 columns, 3 classes, 50 trees with one question, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 166.277 | 164.946 | 174.875 | 619.96 | 368.872 | 5145.35 | 1541.85 | 24.2031 | 14.1719 |
| sklearn | 5 | 1947.87 | 1479.07 | 2384.92 | 1833.63 | 96.0011 | 11149.8 | 5953.5 | 161.109 | 4.70312 |
| sklearn_1t | 5 | 1523.31 | 1486.62 | 1689.12 | 1432.72 | 91.6168 | 11154.3 | 6047.74 | 161 | 3.76562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.7146 | 9.16127 |
| cpu_ms | 2.95766 | 2.31099 |
| minstructions | 2.16696 | 2.16783 |
| peak_rss_mib | 6.65655 | 6.65203 |
| work_rss_mib | 0.331863 | 0.265711 |
