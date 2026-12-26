---
schema: sanguine-bench/v1
case: DecisionTreeClassifier
module: tree
features: tree.DecisionTreeClassifier
workload: 20000 rows, 20 columns, 3 classes, fully grown, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8793
heap_bytes_per_run: 14657272
---

# DecisionTreeClassifier

20000 rows, 20 columns, 3 classes, fully grown, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 24.9164 | 24.5975 | 26.273 | 39.7944 | 158.557 | 575.312 | 145.199 | 23.1875 | 13.2812 |
| sklearn | 5 | 276.684 | 274.534 | 279.315 | 257.31 | 92.8362 | 2232.47 | 1064.1 | 153.797 | 1.54688 |
| sklearn_1t | 5 | 283.441 | 278.427 | 294.436 | 263.636 | 92.7054 | 2228.08 | 1078.45 | 153.812 | 1.51562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.1045 | 11.3757 |
| cpu_ms | 6.466 | 6.62496 |
| minstructions | 3.88046 | 3.87282 |
| peak_rss_mib | 6.63275 | 6.63342 |
| work_rss_mib | 0.116471 | 0.114118 |
