---
schema: sanguine-bench/v1
case: sparse_RadiusNeighborsRegressor
module: neighbors
features: neighbors.RadiusNeighborsRegressor
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 11172
heap_bytes_per_run: 55532912
---

# sparse_RadiusNeighborsRegressor

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 19 | 15.5668 | 14.5071 | 19.381 | 112.513 | 694.826 | 1372.27 | 334.316 | 46.9062 | 36.5156 |
| sklearn | 5 | 272.449 | 248.067 | 297.043 | 326.902 | 119.187 | 1435.98 | 531.816 | 427.125 | 286.969 |
| sklearn_1t | 5 | 135.905 | 122.51 | 163.884 | 391.961 | 276.648 | 1447.32 | 520.997 | 426.328 | 286.062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.502 | 8.73048 |
| cpu_ms | 2.90545 | 3.48368 |
| minstructions | 1.04643 | 1.0547 |
| peak_rss_mib | 9.10593 | 9.08894 |
| work_rss_mib | 7.85879 | 7.83398 |
