---
schema: sanguine-bench/v1
case: sparse_MLPRegressor
module: neural_network
features: neural_network.MLPRegressor
workload: 5000 rows, 2000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 7.77e-16
max_rel_error: 7.77e-16
heap_allocs_per_run: 1883
heap_bytes_per_run: 102278336
---

# sparse_MLPRegressor

5000 rows, 2000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 32.1552 | 31.9121 | 36.6945 | 32.7416 | 99.5617 | 664.945 | 127.907 | 16.6406 | 1.125 |
| sklearn | 7 | 44.3972 | 44.0088 | 44.8766 | 37.4756 | 84.4079 | 579.267 | 158.874 | 149.031 | 0.296875 |
| sklearn_1t | 7 | 44.3509 | 44.1584 | 44.908 | 34.8777 | 78.5038 | 577.448 | 150.234 | 149.109 | 0.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.38071 | 1.37927 |
| cpu_ms | 1.14459 | 1.06524 |
| minstructions | 0.871149 | 0.868415 |
| peak_rss_mib | 8.95587 | 8.96056 |
| work_rss_mib | 0.263889 | 0.166667 |
