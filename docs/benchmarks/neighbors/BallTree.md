---
schema: sanguine-bench/v1
case: BallTree
module: neighbors
features: neighbors.BallTree
workload: 50000 rows, 3 columns, 5 neighbours of each
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 9.3e-16
max_rel_error: 9.3e-16
heap_allocs_per_run: 14104
heap_bytes_per_run: 15534928
---

# BallTree

50000 rows, 3 columns, 5 neighbours of each

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 197.659 | 190.425 | 199.897 | 1659.18 | 844.212 | 16764.7 | 5218.64 | 21.8281 | 14.5 |
| sklearn | 5 | 838.956 | 816.575 | 919.145 | 824.911 | 96.7627 | 15140.3 | 3340.02 | 154.375 | 7.79688 |
| sklearn_1t | 5 | 856.775 | 845.15 | 866.317 | 832.03 | 97.126 | 15141.5 | 3377.32 | 154.375 | 7.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.24445 | 4.3346 |
| cpu_ms | 0.497179 | 0.50147 |
| minstructions | 0.903107 | 0.903177 |
| peak_rss_mib | 7.0723 | 7.0723 |
| work_rss_mib | 0.537716 | 0.534483 |
