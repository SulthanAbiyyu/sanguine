---
schema: sanguine-bench/v1
case: GradientBoostingClassifier
module: ensemble
features: ensemble.GradientBoostingClassifier
workload: 10000 rows, 20 columns, 3 classes, 300 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 46095
heap_bytes_per_run: 369422535
---

# GradientBoostingClassifier

10000 rows, 20 columns, 3 classes, 300 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 205.212 | 190.95 | 227.468 | 907.445 | 436.987 | 14246.1 | 3032.84 | 30.2344 | 21.7969 |
| sklearn | 5 | 9570.12 | 9535.68 | 9901.46 | 9612.82 | 99.406 | 71876.3 | 38563.7 | 142.016 | 2.75 |
| sklearn_1t | 5 | 9608.48 | 9589.25 | 9622.54 | 9573.98 | 99.6482 | 71856 | 38532.6 | 141.469 | 1.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 46.6354 | 46.8223 |
| cpu_ms | 10.5933 | 10.5505 |
| minstructions | 5.04532 | 5.04389 |
| peak_rss_mib | 4.69716 | 4.67907 |
| work_rss_mib | 0.126165 | 0.0874552 |
