---
schema: sanguine-bench/v1
case: sparse_StackingRegressor
module: ensemble
features: ensemble.StackingRegressor
workload: 5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6, 5 splits
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 6165
heap_bytes_per_run: 175692948
---

# sparse_StackingRegressor

5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 32.721 | 32.4381 | 37.4913 | 143.724 | 428.983 | 1803.23 | 475.087 | 29.4219 | 15.0625 |
| sklearn | 5 | 169.947 | 169.716 | 170.324 | 166.821 | 98.1258 | 1648.3 | 681.159 | 149.219 | 1.53125 |
| sklearn_1t | 5 | 171.061 | 170.437 | 186.313 | 167.771 | 96.4738 | 1664.57 | 683.097 | 149.156 | 1.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.19381 | 5.22787 |
| cpu_ms | 1.1607 | 1.16731 |
| minstructions | 0.914083 | 0.923107 |
| peak_rss_mib | 5.07169 | 5.06957 |
| work_rss_mib | 0.10166 | 0.0892116 |
