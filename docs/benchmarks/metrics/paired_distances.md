---
schema: sanguine-bench/v1
case: paired_distances
module: metrics
features: metrics.pairwise.paired_distances
workload: 20000 row pairs, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 2.94e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 160008
---

# paired_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1608 | 0.189125 | 0.152834 | 0.198334 | 0.385415 | 206.839 | 9.79887 | 1.30913 | 8.95312 | 0.9375 |
| sklearn | 976 | 0.305333 | 0.298542 | 0.31925 | 0.270451 | 88.055 | 6.41278 | 1.08339 | 144.156 | 2.71875 |
| sklearn_1t | 976 | 0.305458 | 0.298458 | 0.317209 | 0.248872 | 80.9948 | 6.4374 | 1.08504 | 144.484 | 3.01562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.61445 | 1.61511 |
| cpu_ms | 0.701716 | 0.645726 |
| minstructions | 0.65444 | 0.656953 |
| peak_rss_mib | 16.1012 | 16.1379 |
| work_rss_mib | 2.9 | 3.21667 |
