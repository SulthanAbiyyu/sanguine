---
schema: sanguine-bench/v1
case: StratifiedGroupKFold
module: model_selection
features: model_selection.StratifiedGroupKFold
workload: 20000 rows, 200 groups, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 139
heap_bytes_per_run: 1590404
---

# StratifiedGroupKFold

20000 rows, 200 groups, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1143 | 0.261416 | 0.260125 | 0.269208 | 0.262378 | 99.9092 | 6.74082 | 1.05859 | 7.375 | 0.609375 |
| sklearn | 16 | 19.9457 | 19.7941 | 20.4462 | 16.2134 | 81.1799 | 408.884 | 70.2155 | 140.719 | 0.0625 |
| sklearn_1t | 15 | 20.0806 | 19.8661 | 20.2955 | 16.3864 | 81.6814 | 407.644 | 70.8615 | 140.641 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 76.2986 | 76.8148 |
| cpu_ms | 61.794 | 62.4534 |
| minstructions | 60.6579 | 60.4739 |
| peak_rss_mib | 19.0805 | 19.0699 |
| work_rss_mib | 0.102564 | 0 |
