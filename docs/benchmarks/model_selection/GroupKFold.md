---
schema: sanguine-bench/v1
case: GroupKFold
module: model_selection
features: model_selection.GroupKFold
workload: 200000 rows, 1000 groups, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 153
heap_bytes_per_run: 13720368
---

# GroupKFold

200000 rows, 1000 groups, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 175 | 1.71717 | 1.70867 | 1.75417 | 1.71748 | 99.7832 | 47.9005 | 6.93759 | 11.0469 | 0.703125 |
| sklearn | 19 | 15.8822 | 15.7353 | 16.1594 | 14.6346 | 91.956 | 128.469 | 61.0106 | 149.516 | 7.8125 |
| sklearn_1t | 19 | 15.9241 | 15.8095 | 16.0909 | 13.3671 | 83.904 | 125.313 | 57.6325 | 149.109 | 7.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.24908 | 9.27349 |
| cpu_ms | 8.52096 | 7.78296 |
| minstructions | 2.682 | 2.61611 |
| peak_rss_mib | 13.5347 | 13.4979 |
| work_rss_mib | 11.1111 | 10.5778 |
