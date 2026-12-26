---
schema: sanguine-bench/v1
case: BaggingClassifier
module: ensemble
features: ensemble.BaggingClassifier
workload: 20000 rows, 20 columns, 3 classes, 10 trees, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 63596
heap_bytes_per_run: 171011556
---

# BaggingClassifier

20000 rows, 20 columns, 3 classes, 10 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 214.25 | 206.31 | 244.205 | 349.745 | 159.7 | 4115.4 | 1155.77 | 38.6562 | 28.5312 |
| sklearn | 5 | 1772.32 | 1765.49 | 3236.84 | 2271.26 | 102.292 | 14262.3 | 7158.38 | 168.203 | 10.6875 |
| sklearn_1t | 5 | 1791.4 | 1763.09 | 1839.75 | 1744.04 | 97.1378 | 14283.1 | 7095.68 | 168.109 | 10.8906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.27219 | 8.36125 |
| cpu_ms | 6.49404 | 4.9866 |
| minstructions | 3.46559 | 3.47064 |
| peak_rss_mib | 4.35125 | 4.34883 |
| work_rss_mib | 0.374589 | 0.381709 |
