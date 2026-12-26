---
schema: sanguine-bench/v1
case: Ridge
module: linear_model
features: linear_model.Ridge
workload: 20000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.27e-13
max_rel_error: 1.59e-13
heap_allocs_per_run: 29
heap_bytes_per_run: 956072
---

# Ridge

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 225 | 1.33038 | 1.31488 | 1.37046 | 1.33658 | 99.8134 | 35.5833 | 4.72511 | 15.0156 | 0.953125 |
| sklearn | 188 | 1.58758 | 1.55742 | 1.68658 | 1.33959 | 83.5893 | 28.0394 | 5.70184 | 155.312 | 7.71875 |
| sklearn_1t | 188 | 1.58717 | 1.55908 | 1.68492 | 1.32551 | 82.7862 | 28.0916 | 5.64976 | 155.156 | 7.64062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.19334 | 1.19302 |
| cpu_ms | 1.00225 | 0.991717 |
| minstructions | 0.787995 | 0.789462 |
| peak_rss_mib | 10.3434 | 10.333 |
| work_rss_mib | 8.09836 | 8.01639 |
