---
schema: sanguine-bench/v1
case: LeaveOneGroupOut
module: model_selection
features: model_selection.LeaveOneGroupOut
workload: 200000 rows, 5 groups
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 95
heap_bytes_per_run: 11427156
---

# LeaveOneGroupOut

200000 rows, 5 groups

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 192 | 1.5554 | 1.54492 | 1.607 | 1.55774 | 99.5395 | 43.8264 | 6.29818 | 10.5938 | 0.25 |
| sklearn | 57 | 5.30121 | 5.25567 | 5.43562 | 4.28395 | 80.5528 | 55.2796 | 18.5298 | 144.734 | 2.875 |
| sklearn_1t | 57 | 5.302 | 5.24725 | 5.41175 | 4.42381 | 83.2991 | 55.7487 | 19.0444 | 144.438 | 3.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.40827 | 3.40878 |
| cpu_ms | 2.7501 | 2.83989 |
| minstructions | 1.26133 | 1.27204 |
| peak_rss_mib | 13.6622 | 13.6342 |
| work_rss_mib | 11.5 | 12.125 |
