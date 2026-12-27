---
schema: sanguine-bench/v1
case: sparse_TunedThresholdClassifierCV
module: model_selection
features: model_selection.TunedThresholdClassifierCV
workload: 10000 rows, 2000 columns, 40 values a row, 2 classes, LogisticRegression
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 9.81e-05
max_rel_error: 5.45e-05
heap_allocs_per_run: 41360
heap_bytes_per_run: 379137936
---

# sparse_TunedThresholdClassifierCV

10000 rows, 2000 columns, 40 values a row, 2 classes, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 145.392 | 145.127 | 151.369 | 146.248 | 99.8162 | 4238.94 | 587.134 | 29.25 | 7.03125 |
| sklearn | 5 | 608.555 | 604.177 | 625.516 | 602.282 | 98.6063 | 11840.8 | 2386.4 | 160.562 | 2.85938 |
| sklearn_1t | 5 | 605.68 | 604.743 | 607.234 | 599.778 | 98.9657 | 11854.8 | 2377.78 | 160.578 | 2.82812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.18562 | 4.16585 |
| cpu_ms | 4.11821 | 4.10109 |
| minstructions | 2.79333 | 2.79663 |
| peak_rss_mib | 5.48932 | 5.48985 |
| work_rss_mib | 0.406667 | 0.402222 |
