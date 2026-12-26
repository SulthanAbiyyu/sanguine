---
schema: sanguine-bench/v1
case: DecisionTreeClassifier
module: tree
features: tree.DecisionTreeClassifier
workload: 20000 rows, 20 columns, 3 classes, fully grown, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8774
heap_bytes_per_run: 14391712
---

# DecisionTreeClassifier

20000 rows, 20 columns, 3 classes, fully grown, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 13 | 24.5565 | 24.4522 | 24.7368 | 39.6239 | 161.401 | 578.832 | 143.708 | 22.6094 | 12.5156 |
| sklearn | 5 | 279.117 | 276.056 | 280.261 | 268.306 | 96.3317 | 2232.45 | 1098.68 | 158.984 | 1.78125 |
| sklearn_1t | 5 | 278.291 | 277.96 | 295.136 | 269.262 | 95.5917 | 2239.81 | 1098.81 | 158.938 | 1.64062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.3663 | 11.3327 |
| cpu_ms | 6.77132 | 6.79544 |
| minstructions | 3.85681 | 3.86954 |
| peak_rss_mib | 7.03179 | 7.02972 |
| work_rss_mib | 0.142322 | 0.131086 |
