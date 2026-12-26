---
schema: sanguine-bench/v1
case: ExtraTreesClassifier
module: ensemble
features: ensemble.ExtraTreesClassifier
workload: 10000 rows, 20 columns, 3 classes, 100 trees, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1709
heap_bytes_per_run: 29297668
---

# ExtraTreesClassifier

10000 rows, 20 columns, 3 classes, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 84.5703 | 82.4258 | 86.4949 | 741.639 | 880.934 | 6960.98 | 2431.45 | 150.953 | 142.688 |
| sklearn | 5 | 746.655 | 745.468 | 801.537 | 759.282 | 99.1694 | 7456.07 | 3050.91 | 277.391 | 122.312 |
| sklearn_1t | 5 | 768.356 | 755.838 | 819.207 | 762.139 | 98.0992 | 7452.16 | 3069.08 | 276.453 | 121.266 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.8288 | 9.08541 |
| cpu_ms | 1.02379 | 1.02764 |
| minstructions | 1.07112 | 1.07056 |
| peak_rss_mib | 1.83759 | 1.83138 |
| work_rss_mib | 0.857205 | 0.849869 |
