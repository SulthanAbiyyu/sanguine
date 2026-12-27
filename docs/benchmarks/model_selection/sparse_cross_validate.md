---
schema: sanguine-bench/v1
case: sparse_cross_validate
module: model_selection
features: model_selection.cross_validate
workload: 10000 rows, 2000 columns, 40 values a row, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1602
heap_bytes_per_run: 62855824
---

# sparse_cross_validate

10000 rows, 2000 columns, 40 values a row, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 54.4061 | 49.0335 | 58.4862 | 53.6169 | 99.1959 | 1486.35 | 195.828 | 28.6406 | 6.34375 |
| sklearn | 5 | 74.9862 | 73.122 | 158.351 | 37.6697 | 39.7839 | 1375.02 | 179.927 | 164.297 | 6.8125 |
| sklearn_1t | 5 | 76.0941 | 74.3915 | 81.638 | 70.9818 | 91.2738 | 1360.02 | 269.199 | 161.906 | 4.39062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.37827 | 1.39863 |
| cpu_ms | 0.702571 | 1.32387 |
| minstructions | 0.925094 | 0.915004 |
| peak_rss_mib | 5.7365 | 5.65303 |
| work_rss_mib | 1.07389 | 0.692118 |
