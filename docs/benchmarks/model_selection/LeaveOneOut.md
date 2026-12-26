---
schema: sanguine-bench/v1
case: LeaveOneOut
module: model_selection
features: model_selection.LeaveOneOut
workload: 2000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4022
heap_bytes_per_run: 550184
---

# LeaveOneOut

2000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6324 | 0.047042 | 0.044958 | 0.050583 | 0.0472749 | 99.7824 | 1.38906 | 0.191205 | 6.82812 | 0.734375 |
| sklearn | 56 | 5.44146 | 5.31571 | 5.54642 | 3.81821 | 70.0472 | 121.136 | 17.5152 | 140.766 | 0 |
| sklearn_1t | 56 | 5.46021 | 5.29083 | 5.59696 | 3.95695 | 72.5381 | 120.684 | 17.9252 | 140.562 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 115.672 | 116.071 |
| cpu_ms | 80.7661 | 83.7007 |
| minstructions | 87.2068 | 86.8814 |
| peak_rss_mib | 20.6156 | 20.5858 |
| work_rss_mib | 0 | 0 |
