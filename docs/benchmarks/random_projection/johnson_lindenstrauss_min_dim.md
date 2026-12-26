---
schema: sanguine-bench/v1
case: johnson_lindenstrauss_min_dim
module: random_projection
features: random_projection.johnson_lindenstrauss_min_dim
workload: 1000000 numbers of rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 20
heap_bytes_per_run: 24777368
---

# johnson_lindenstrauss_min_dim

1000000 numbers of rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 227 | 1.31158 | 1.28608 | 1.38013 | 4.58131 | 346.52 | 69.5545 | 15.2185 | 46.3438 | 25.2656 |
| sklearn | 112 | 2.66958 | 2.63596 | 2.73883 | 2.08772 | 77.8471 | 72.6823 | 9.22412 | 181.672 | 23.1406 |
| sklearn_1t | 112 | 2.6634 | 2.64158 | 2.73946 | 2.39193 | 89.2982 | 72.6862 | 9.96952 | 181.922 | 23.5781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.03539 | 2.03067 |
| cpu_ms | 0.455703 | 0.522106 |
| minstructions | 1.04497 | 1.04502 |
| peak_rss_mib | 3.92009 | 3.92549 |
| work_rss_mib | 0.915894 | 0.93321 |
