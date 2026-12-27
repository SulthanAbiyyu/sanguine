---
schema: sanguine-bench/v1
case: RandomForestClassifier
module: ensemble
features: ensemble.RandomForestClassifier
workload: 10000 rows, 20 columns, 3 classes, 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16167
heap_bytes_per_run: 65456520
---

# RandomForestClassifier

10000 rows, 20 columns, 3 classes, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 82.6491 | 77.7479 | 88.7791 | 726.28 | 878.085 | 9336.58 | 2393.86 | 81.875 | 73.4375 |
| sklearn | 5 | 2057.78 | 2043.38 | 2074.88 | 2052.33 | 99.706 | 17256.7 | 8282.94 | 177.281 | 38 |
| sklearn_1t | 5 | 2042.05 | 2036.59 | 2061.38 | 2040.45 | 99.7112 | 17288.8 | 8240.14 | 177.406 | 38.1094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 24.8978 | 24.7075 |
| cpu_ms | 2.82581 | 2.80945 |
| minstructions | 1.84829 | 1.85173 |
| peak_rss_mib | 2.16527 | 2.16679 |
| work_rss_mib | 0.517447 | 0.518936 |
