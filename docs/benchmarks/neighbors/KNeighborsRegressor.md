---
schema: sanguine-bench/v1
case: KNeighborsRegressor
module: neighbors
features: neighbors.KNeighborsRegressor
workload: 20000 rows, 5 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 24938
heap_bytes_per_run: 8753600
---

# KNeighborsRegressor

20000 rows, 5 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 17 | 18.6626 | 18.4627 | 19.5784 | 149.545 | 796.106 | 1118.51 | 491.2 | 14.8594 | 7.67188 |
| sklearn | 5 | 69.7027 | 69.5752 | 69.8174 | 63.1873 | 90.6721 | 1265.66 | 261.794 | 146.219 | 0.328125 |
| sklearn_1t | 5 | 69.0129 | 68.9393 | 69.2934 | 62.5633 | 90.5971 | 1291.1 | 266.401 | 146.469 | 0.640625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.73489 | 3.69793 |
| cpu_ms | 0.42253 | 0.418357 |
| minstructions | 1.13156 | 1.1543 |
| peak_rss_mib | 9.84017 | 9.85699 |
| work_rss_mib | 0.0427699 | 0.0835031 |
