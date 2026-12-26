---
schema: sanguine-bench/v1
case: SparseRandomProjection
module: random_projection
features: random_projection.SparseRandomProjection
workload: 5000 rows, 2000 columns, down to 200
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 6.16e-15
max_rel_error: 6.16e-15
heap_allocs_per_run: 2124
heap_bytes_per_run: 28030432
---

# SparseRandomProjection

5000 rows, 2000 columns, down to 200

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 45 | 6.61783 | 6.37358 | 7.10458 | 30.6139 | 457.077 | 306.102 | 102.403 | 101.359 | 18.75 |
| sklearn | 8 | 38.6206 | 38.1353 | 39.5704 | 32.0704 | 82.9324 | 253.015 | 139.031 | 322.234 | 94.9844 |
| sklearn_1t | 8 | 40.4738 | 37.6168 | 49.4595 | 32.8313 | 79.2551 | 252.143 | 139.462 | 322.125 | 95.0312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.83584 | 6.11587 |
| cpu_ms | 1.04758 | 1.07243 |
| minstructions | 0.826569 | 0.82372 |
| peak_rss_mib | 3.17913 | 3.17805 |
| work_rss_mib | 5.06583 | 5.06833 |
