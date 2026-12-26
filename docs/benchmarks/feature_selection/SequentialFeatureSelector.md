---
schema: sanguine-bench/v1
case: SequentialFeatureSelector
module: feature_selection
features: feature_selection.SequentialFeatureSelector
workload: 2000 rows, 3 of 12 columns, Ridge, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4062
heap_bytes_per_run: 16343996
---

# SequentialFeatureSelector

2000 rows, 3 of 12 columns, Ridge, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 124 | 2.42723 | 2.40396 | 2.47083 | 2.4361 | 100.154 | 59.7261 | 9.82116 | 7.28125 | 0.734375 |
| sklearn | 5 | 82.2345 | 81.1381 | 84.694 | 72.4392 | 87.875 | 1198.69 | 303.865 | 151.953 | 0.515625 |
| sklearn_1t | 5 | 82.5391 | 82.1118 | 84.2644 | 72.68 | 87.8253 | 1225.8 | 308.988 | 152.047 | 0.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 33.88 | 34.0055 |
| cpu_ms | 29.7358 | 29.8346 |
| minstructions | 20.0698 | 20.5236 |
| peak_rss_mib | 20.8691 | 20.882 |
| work_rss_mib | 0.702128 | 0.765957 |
