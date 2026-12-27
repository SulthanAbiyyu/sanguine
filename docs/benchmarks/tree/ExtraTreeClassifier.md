---
schema: sanguine-bench/v1
case: ExtraTreeClassifier
module: tree
features: tree.ExtraTreeClassifier
workload: 50000 rows, 20 columns, 3 classes, fully grown, 4 columns per node, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 255
heap_bytes_per_run: 19728588
---

# ExtraTreeClassifier

50000 rows, 20 columns, 3 classes, fully grown, 4 columns per node, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 28.8078 | 28.4935 | 29.2919 | 35.5067 | 123.213 | 479.798 | 137.373 | 31.75 | 16.2656 |
| sklearn | 7 | 44.1972 | 43.371 | 44.5642 | 41.1604 | 93.4496 | 439.183 | 170.557 | 160.094 | 14.6562 |
| sklearn_1t | 7 | 43.598 | 42.9285 | 44.534 | 39.0712 | 89.7893 | 439.775 | 167.361 | 160.016 | 14.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.53421 | 1.51341 |
| cpu_ms | 1.15923 | 1.10039 |
| minstructions | 0.915349 | 0.916583 |
| peak_rss_mib | 5.04232 | 5.03986 |
| work_rss_mib | 0.901057 | 0.887608 |
