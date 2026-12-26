---
schema: sanguine-bench/v1
case: GroupShuffleSplit
module: model_selection
features: model_selection.GroupShuffleSplit
workload: 200000 rows, 1000 groups, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 434
heap_bytes_per_run: 56434440
---

# GroupShuffleSplit

200000 rows, 1000 groups, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 109 | 2.76238 | 2.73513 | 2.81996 | 2.76945 | 100.014 | 65.3345 | 11.1658 | 21.6719 | 11.375 |
| sklearn | 22 | 13.7098 | 13.6099 | 13.9425 | 10.5403 | 76.5864 | 139.738 | 46.8878 | 148.859 | 7.14062 |
| sklearn_1t | 22 | 13.8202 | 13.6095 | 13.9673 | 10.6691 | 77.248 | 135.265 | 47.1189 | 148.719 | 6.59375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.96304 | 5.00302 |
| cpu_ms | 3.8059 | 3.85241 |
| minstructions | 2.1388 | 2.07034 |
| peak_rss_mib | 6.86878 | 6.86229 |
| work_rss_mib | 0.627747 | 0.57967 |
