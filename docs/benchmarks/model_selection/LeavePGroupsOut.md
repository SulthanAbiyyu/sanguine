---
schema: sanguine-bench/v1
case: LeavePGroupsOut
module: model_selection
features: model_selection.LeavePGroupsOut
workload: 200000 rows, every pair of 5 groups
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 190
heap_bytes_per_run: 22049982
---

# LeavePGroupsOut

200000 rows, every pair of 5 groups

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 139 | 2.15546 | 2.14442 | 2.19071 | 2.15228 | 99.5378 | 54.2394 | 8.70372 | 10.5781 | 0.25 |
| sklearn | 14 | 22.3408 | 22.2137 | 22.5249 | 17.8216 | 79.7515 | 192.12 | 78.6494 | 144.391 | 1.96875 |
| sklearn_1t | 14 | 22.3524 | 22.2384 | 22.6302 | 19.1293 | 85.4966 | 196.549 | 81.7195 | 144.703 | 2.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.3647 | 10.3701 |
| cpu_ms | 8.28034 | 8.88794 |
| minstructions | 3.54208 | 3.62373 |
| peak_rss_mib | 13.6499 | 13.6795 |
| work_rss_mib | 7.875 | 10.75 |
