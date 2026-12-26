---
schema: sanguine-bench/v1
case: ClassicalMDS
module: manifold
features: manifold.ClassicalMDS
workload: 1000 rows on a rolled up strip
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.92e-13
max_rel_error: 1.9e-13
heap_allocs_per_run: 431
heap_bytes_per_run: 18105920
---

# ClassicalMDS

1000 rows on a rolled up strip

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 81 | 3.73083 | 3.46979 | 3.78354 | 10.058 | 270.878 | 107.583 | 32.9922 | 23.4375 | 16.9531 |
| sklearn | 8 | 40.7489 | 40.1208 | 42.346 | 36.7984 | 90.0182 | 349.531 | 134.125 | 187.406 | 33.1406 |
| sklearn_1t | 8 | 40.6809 | 40.5044 | 41.1682 | 34.7543 | 85.3002 | 342.867 | 133.232 | 186.078 | 32.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.9222 | 10.904 |
| cpu_ms | 3.65863 | 3.4554 |
| minstructions | 3.24895 | 3.18701 |
| peak_rss_mib | 7.996 | 7.93933 |
| work_rss_mib | 1.95484 | 1.89124 |
