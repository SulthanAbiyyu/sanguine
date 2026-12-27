---
schema: sanguine-bench/v1
case: targets_ExtraTreesClassifier
module: ensemble
features: ensemble.ExtraTreesClassifier
workload: 10000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1848
heap_bytes_per_run: 53736492
---

# targets_ExtraTreesClassifier

10000 rows, 20 columns, 3 targets with 3, 2 and 2 classes, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 145.752 | 142.5 | 147.601 | 1292.3 | 888.521 | 15233.7 | 4200.63 | 252.359 | 243.828 |
| sklearn | 5 | 1003.45 | 1002.82 | 1028.5 | 1003.23 | 99.3971 | 11324.1 | 4061.77 | 403.281 | 263.266 |
| sklearn_1t | 5 | 1008.5 | 1002.1 | 1009.31 | 1003.91 | 99.6868 | 11357 | 4069.23 | 403.656 | 263.672 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.88465 | 6.9193 |
| cpu_ms | 0.776311 | 0.776834 |
| minstructions | 0.743357 | 0.745522 |
| peak_rss_mib | 1.59804 | 1.59953 |
| work_rss_mib | 1.07972 | 1.08138 |
