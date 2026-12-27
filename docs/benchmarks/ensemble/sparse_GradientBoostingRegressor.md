---
schema: sanguine-bench/v1
case: sparse_GradientBoostingRegressor
module: ensemble
features: ensemble.GradientBoostingRegressor
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 2.22e-16
max_rel_error: 1.14e-16
heap_allocs_per_run: 3745
heap_bytes_per_run: 42432832
---

# sparse_GradientBoostingRegressor

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 28.0615 | 26.8164 | 35.6818 | 144.584 | 481.838 | 1641.92 | 441.908 | 24.9688 | 10.6094 |
| sklearn | 5 | 224.498 | 222.824 | 236.349 | 236.318 | 104.071 | 1983.15 | 888.2 | 148.156 | 1.39062 |
| sklearn_1t | 5 | 223.279 | 221.853 | 223.785 | 211.681 | 94.874 | 1985.95 | 882.718 | 148.062 | 1.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.00022 | 7.95677 |
| cpu_ms | 1.63447 | 1.46407 |
| minstructions | 1.20783 | 1.20953 |
| peak_rss_mib | 5.93367 | 5.92991 |
| work_rss_mib | 0.131075 | 0.11782 |
