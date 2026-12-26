---
schema: sanguine-bench/v1
case: permutation_importance
module: inspection
features: inspection.permutation_importance
workload: A tree with 6 levels, 5000 rows, 20 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.22e-16
max_rel_error: 1.65e-16
heap_allocs_per_run: 912
heap_bytes_per_run: 15359536
---

# permutation_importance

A tree with 6 levels, 5000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 55 | 5.55054 | 5.32388 | 5.64996 | 10.5858 | 190.986 | 181.596 | 35.5728 | 11.4375 | 0.578125 |
| sklearn | 12 | 25.5524 | 25.1995 | 26.5326 | 19.3975 | 75.449 | 424.403 | 87.1921 | 156.141 | 0.171875 |
| sklearn_1t | 12 | 25.3097 | 24.8181 | 25.9194 | 19.1818 | 75.7368 | 425.288 | 86.2076 | 155.984 | 0.078125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.60358 | 4.55987 |
| cpu_ms | 1.83241 | 1.81203 |
| minstructions | 2.33707 | 2.34195 |
| peak_rss_mib | 13.6516 | 13.638 |
| work_rss_mib | 0.297297 | 0.135135 |
