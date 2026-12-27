---
schema: sanguine-bench/v1
case: sparse_KNeighborsRegressor
module: neighbors
features: neighbors.KNeighborsRegressor
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8880
heap_bytes_per_run: 49906096
---

# sparse_KNeighborsRegressor

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 21 | 15.4102 | 11.827 | 17.5135 | 122.69 | 814.849 | 1546.65 | 331.941 | 20.9375 | 10.5312 |
| sklearn | 5 | 269.956 | 265.985 | 280.247 | 291.789 | 107.712 | 1558.74 | 1083.9 | 689.906 | 549.797 |
| sklearn_1t | 5 | 620.284 | 587.201 | 658.537 | 571 | 92.1623 | 1587.85 | 1146.53 | 693.172 | 552.922 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.518 | 40.2514 |
| cpu_ms | 2.37825 | 4.654 |
| minstructions | 1.00781 | 1.02664 |
| peak_rss_mib | 32.9507 | 33.1067 |
| work_rss_mib | 52.2062 | 52.503 |
