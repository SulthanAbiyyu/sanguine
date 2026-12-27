---
schema: sanguine-bench/v1
case: DecisionTreeRegressor
module: tree
features: tree.DecisionTreeRegressor
workload: 20000 rows, 20 columns, at least 5 rows per leaf, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.33e-15
max_rel_error: 1.33e-15
heap_allocs_per_run: 13389
heap_bytes_per_run: 16824668
---

# DecisionTreeRegressor

20000 rows, 20 columns, at least 5 rows per leaf, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.5922 | 20.1002 | 20.7835 | 34.0524 | 165.575 | 627.142 | 125.718 | 24.1875 | 14.125 |
| sklearn | 5 | 287.039 | 285.285 | 288.674 | 275.001 | 95.8098 | 2430.46 | 1130.33 | 142.938 | 2.1875 |
| sklearn_1t | 5 | 289.529 | 288.477 | 302.986 | 278.641 | 95.2399 | 2457.24 | 1143.91 | 143.062 | 2.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.9392 | 14.0601 |
| cpu_ms | 8.07582 | 8.18271 |
| minstructions | 3.87545 | 3.91815 |
| peak_rss_mib | 5.90956 | 5.91473 |
| work_rss_mib | 0.154867 | 0.168142 |
