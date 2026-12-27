---
schema: sanguine-bench/v1
case: sparse_NearestCentroid
module: neighbors
features: neighbors.NearestCentroid
workload: 50000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 5.02e-13
max_rel_error: 5.02e-13
heap_allocs_per_run: 50058
heap_bytes_per_run: 8479660
---

# sparse_NearestCentroid

50000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 38 | 7.60685 | 7.42792 | 9.03313 | 13.0139 | 164.216 | 204.7 | 36.6334 | 52.8594 | 8.5 |
| sklearn | 5 | 881.975 | 860.365 | 924.732 | 956.183 | 107.741 | 11983.1 | 3803.39 | 2633.73 | 2451.34 |
| sklearn_1t | 5 | 842.478 | 830.106 | 896.503 | 850.931 | 99.297 | 11606.3 | 3491.07 | 2651.22 | 2468.83 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 115.945 | 110.753 |
| cpu_ms | 73.4738 | 65.3862 |
| minstructions | 58.5399 | 56.6992 |
| peak_rss_mib | 49.8253 | 50.1561 |
| work_rss_mib | 288.393 | 290.45 |
