---
schema: sanguine-bench/v1
case: HistGradientBoostingClassifier
module: ensemble
features: ensemble.HistGradientBoostingClassifier
workload: 100000 rows, 20 columns, 3 classes, up to 300 trees with 31 leaves, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.28e-15
max_rel_error: 1.28e-15
heap_allocs_per_run: 121824
heap_bytes_per_run: 343860184
---

# HistGradientBoostingClassifier

100000 rows, 20 columns, 3 classes, up to 300 trees with 31 leaves, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 1224.34 | 1121.37 | 1337.48 | 5492.17 | 449.069 | 39076.4 | 11000.2 | 113.312 | 89.1875 |
| sklearn | 5 | 4367.37 | 3180.44 | 5122.02 | 21433.5 | 501.039 | 136730 | 45243 | 218.75 | 49.7656 |
| sklearn_1t | 5 | 3134.96 | 3060.17 | 3320.67 | 3313.63 | 104.419 | 28275.3 | 7619.34 | 209.891 | 41.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.56712 | 2.56052 |
| cpu_ms | 3.90256 | 0.603337 |
| minstructions | 3.49904 | 0.723591 |
| peak_rss_mib | 1.9305 | 1.85232 |
| work_rss_mib | 0.557989 | 0.463034 |
