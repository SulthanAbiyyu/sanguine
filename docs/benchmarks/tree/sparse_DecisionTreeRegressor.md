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
heap_allocs_per_run: 660
heap_bytes_per_run: 56281528
---

# sparse_DecisionTreeRegressor

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 26.1393 | 26.058 | 26.4163 | 114.501 | 437.421 | 1427.68 | 387.148 | 63.6719 | 25.4062 |
| sklearn | 5 | 190.401 | 186.613 | 193.208 | 181.618 | 95.4312 | 1774.12 | 753.178 | 174.953 | 0.25 |
| sklearn_1t | 5 | 184.616 | 184.198 | 187.48 | 177.312 | 95.5844 | 1792.67 | 744.752 | 174.969 | 0.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.2841 | 7.0628 |
| cpu_ms | 1.58617 | 1.54856 |
| minstructions | 1.24266 | 1.25565 |
| peak_rss_mib | 2.74773 | 2.74798 |
| work_rss_mib | 0.0098401 | 0.0123001 |
