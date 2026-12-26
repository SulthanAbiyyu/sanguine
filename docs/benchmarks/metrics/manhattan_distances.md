---
schema: sanguine-bench/v1
case: manhattan_distances
module: metrics
features: metrics.pairwise.manhattan_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 7.11e-15
max_rel_error: 3.51e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# manhattan_distances

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 871 | 0.342125 | 0.308375 | 0.36725 | 2.45822 | 713.634 | 30.7766 | 7.61308 | 18.2344 | 16.0312 |
| sklearn | 111 | 2.65696 | 2.62513 | 2.90379 | 2.47077 | 91.1339 | 86.6268 | 9.69619 | 150.109 | 15.1562 |
| sklearn_1t | 113 | 2.65413 | 2.62608 | 2.69617 | 2.21747 | 83.3309 | 87.0916 | 9.56667 | 150 | 15.0781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.76605 | 7.75776 |
| cpu_ms | 1.0051 | 0.902065 |
| minstructions | 2.81469 | 2.8298 |
| peak_rss_mib | 8.23222 | 8.22622 |
| work_rss_mib | 0.945419 | 0.940546 |
