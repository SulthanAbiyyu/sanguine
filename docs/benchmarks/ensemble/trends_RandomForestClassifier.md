---
schema: sanguine-bench/v1
case: trends_RandomForestClassifier
module: ensemble
features: ensemble.RandomForestClassifier
workload: 10000 rows, 20 columns, one pushing up and one down, 2 classes, 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 9792
heap_bytes_per_run: 74568012
---

# trends_RandomForestClassifier

10000 rows, 20 columns, one pushing up and one down, 2 classes, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 68.7221 | 66.9778 | 79.479 | 612.156 | 868.792 | 8042.42 | 2009.56 | 65.625 | 57.1719 |
| sklearn | 5 | 1837.91 | 1835.69 | 1858.98 | 1837.31 | 99.7466 | 16652.7 | 7472.54 | 158.156 | 18.4531 |
| sklearn_1t | 5 | 1839.14 | 1836.49 | 1863.78 | 1834.94 | 99.549 | 16680.4 | 7469.71 | 157.375 | 18 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 26.744 | 26.762 |
| cpu_ms | 3.00138 | 2.99751 |
| minstructions | 2.07061 | 2.07405 |
| peak_rss_mib | 2.41 | 2.3981 |
| work_rss_mib | 0.322766 | 0.31484 |
