---
schema: sanguine-bench/v1
case: PLSSVD
module: cross_decomposition
features: cross_decomposition.PLSSVD
workload: 20000 rows, 50 and 10 columns, 3 directions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 7.22e-16
max_rel_error: 7.22e-16
heap_allocs_per_run: 123
heap_bytes_per_run: 9654976
---

# PLSSVD

20000 rows, 50 and 10 columns, 3 directions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 271 | 1.10283 | 1.02179 | 1.15517 | 2.58825 | 233.779 | 45.0925 | 8.92889 | 26.7031 | 10.2656 |
| sklearn | 98 | 3.05562 | 2.99363 | 3.23408 | 2.42734 | 78.852 | 54.1796 | 10.4191 | 177.078 | 9.28125 |
| sklearn_1t | 98 | 3.06204 | 2.99317 | 3.21404 | 2.37679 | 77.3087 | 54.9719 | 10.4566 | 177.031 | 9.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.7707 | 2.77652 |
| cpu_ms | 0.937832 | 0.918299 |
| minstructions | 1.20152 | 1.21909 |
| peak_rss_mib | 6.63136 | 6.62961 |
| work_rss_mib | 0.90411 | 0.90411 |
