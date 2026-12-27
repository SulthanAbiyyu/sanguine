---
schema: sanguine-bench/v1
case: sparse_cross_val_score
module: model_selection
features: model_selection.cross_val_score
workload: 10000 rows, 2000 columns, 40 values a row, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1591
heap_bytes_per_run: 62534704
---

# sparse_cross_val_score

10000 rows, 2000 columns, 40 values a row, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 46.6514 | 46.506 | 50.1128 | 47.3456 | 100.363 | 1459.79 | 188.418 | 28.0312 | 6 |
| sklearn | 5 | 69.4166 | 69.2774 | 70.1322 | 58.348 | 83.864 | 1327.12 | 237.702 | 160.406 | 3.21875 |
| sklearn_1t | 5 | 69.5996 | 69.014 | 70.2872 | 57.3552 | 82.4732 | 1331.97 | 234.363 | 160.406 | 3.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.48798 | 1.49191 |
| cpu_ms | 1.23238 | 1.21141 |
| minstructions | 0.909122 | 0.912439 |
| peak_rss_mib | 5.72241 | 5.72241 |
| work_rss_mib | 0.536458 | 0.544271 |
