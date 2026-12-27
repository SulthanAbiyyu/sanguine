---
schema: sanguine-bench/v1
case: sparse_DecisionTreeRegressor
module: tree
features: tree.DecisionTreeRegressor
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 622
heap_bytes_per_run: 55154624
---

# sparse_DecisionTreeRegressor

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 30.6206 | 29.1881 | 31.7169 | 129.479 | 425.179 | 1399.54 | 386.673 | 62.7812 | 24.6094 |
| sklearn | 5 | 192.161 | 189.347 | 198.232 | 160.82 | 83.222 | 1780.86 | 744.337 | 173.672 | 0.125 |
| sklearn_1t | 5 | 192.116 | 190.371 | 223.411 | 150.118 | 75.4973 | 1803.71 | 744.403 | 173.531 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.27555 | 6.2741 |
| cpu_ms | 1.24205 | 1.1594 |
| minstructions | 1.27246 | 1.28879 |
| peak_rss_mib | 2.7663 | 2.76406 |
| work_rss_mib | 0.00507937 | 0 |
