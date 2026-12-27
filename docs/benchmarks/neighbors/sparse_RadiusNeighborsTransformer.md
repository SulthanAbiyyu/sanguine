---
schema: sanguine-bench/v1
case: sparse_RadiusNeighborsTransformer
module: neighbors
features: neighbors.RadiusNeighborsTransformer
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 9.31e-10
max_rel_error: 1.26e-16
heap_allocs_per_run: 5208
heap_bytes_per_run: 69356792
---

# sparse_RadiusNeighborsTransformer

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 18 | 16.8035 | 14.4707 | 22.5902 | 110.943 | 639.826 | 1372.87 | 331.485 | 50.9062 | 40.5156 |
| sklearn | 5 | 104.015 | 102.825 | 104.978 | 115.705 | 111.246 | 1436.35 | 386.35 | 437.031 | 296.266 |
| sklearn_1t | 5 | 97.8904 | 97.2111 | 102.578 | 85.2327 | 86.3759 | 1405.43 | 363.543 | 436.781 | 296.312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.19005 | 5.82558 |
| cpu_ms | 1.04292 | 0.768259 |
| minstructions | 1.04624 | 1.02372 |
| peak_rss_mib | 8.58502 | 8.58011 |
| work_rss_mib | 7.31238 | 7.31354 |
