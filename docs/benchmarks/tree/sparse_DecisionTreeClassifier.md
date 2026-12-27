---
schema: sanguine-bench/v1
case: sparse_DecisionTreeClassifier
module: tree
features: tree.DecisionTreeClassifier
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 863
heap_bytes_per_run: 59093348
---

# sparse_DecisionTreeClassifier

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 25.2837 | 24.6973 | 28.0997 | 139.341 | 545.274 | 1643.54 | 464.524 | 65.9688 | 27.7656 |
| sklearn | 5 | 182.603 | 180.637 | 184.098 | 173.858 | 95.2809 | 1499.15 | 712.39 | 174.234 | 0.828125 |
| sklearn_1t | 5 | 181.913 | 180.736 | 183.301 | 176.394 | 96.949 | 1505.71 | 716.258 | 174.375 | 1.07812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.22216 | 7.19489 |
| cpu_ms | 1.24772 | 1.26592 |
| minstructions | 0.912144 | 0.916135 |
| peak_rss_mib | 2.64117 | 2.6433 |
| work_rss_mib | 0.0298255 | 0.0388295 |
