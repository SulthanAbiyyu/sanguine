---
schema: sanguine-bench/v1
case: KDTree
module: neighbors
features: neighbors.KDTree
workload: 50000 rows, 3 columns, 5 neighbours of each
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 9.3e-16
max_rel_error: 9.3e-16
heap_allocs_per_run: 13815
heap_bytes_per_run: 15859760
---

# KDTree

50000 rows, 3 columns, 5 neighbours of each

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 20.8925 | 16.1185 | 55.5185 | 84.6692 | 306.927 | 832.091 | 276.601 | 29.5938 | 22.2656 |
| sklearn | 5 | 61.3742 | 61.1007 | 76.3506 | 66.7103 | 103.529 | 930.338 | 263.865 | 154.609 | 7.85938 |
| sklearn_1t | 5 | 61.6797 | 57.918 | 62.2247 | 48.0773 | 78.8675 | 930.492 | 211.632 | 154.188 | 7.64062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.93762 | 2.95224 |
| cpu_ms | 0.787894 | 0.567826 |
| minstructions | 1.11807 | 1.11826 |
| peak_rss_mib | 5.22439 | 5.21014 |
| work_rss_mib | 0.352982 | 0.343158 |
