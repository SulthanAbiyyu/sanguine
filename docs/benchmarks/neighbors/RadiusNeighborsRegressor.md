---
schema: sanguine-bench/v1
case: RadiusNeighborsRegressor
module: neighbors
features: neighbors.RadiusNeighborsRegressor
workload: 20000 rows, 5 columns, radius 0.8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 33805
heap_bytes_per_run: 90909248
---

# RadiusNeighborsRegressor

20000 rows, 5 columns, radius 0.8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 47.9499 | 46.3051 | 49.7376 | 358.577 | 748.639 | 2731.04 | 1189.03 | 94.0938 | 86.9219 |
| sklearn | 5 | 243.136 | 241.847 | 243.672 | 236.177 | 97.2117 | 4720.13 | 960.843 | 172 | 26.0312 |
| sklearn_1t | 5 | 243.418 | 242.926 | 246.895 | 233.549 | 95.6578 | 4726.48 | 956.933 | 171.828 | 25.9062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.07063 | 5.0765 |
| cpu_ms | 0.658652 | 0.651324 |
| minstructions | 1.72833 | 1.73065 |
| peak_rss_mib | 1.82796 | 1.82614 |
| work_rss_mib | 0.299479 | 0.298041 |
