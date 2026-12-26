---
schema: sanguine-bench/v1
case: paired_euclidean_distances
module: metrics
features: metrics.pairwise.paired_euclidean_distances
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

# paired_euclidean_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 317 | 0.942708 | 0.82225 | 1.03546 | 1.2161 | 128.324 | 13.6932 | 4.28317 | 9.01562 | 1.01562 |
| sklearn | 988 | 0.302125 | 0.295208 | 0.311791 | 0.286212 | 94.3102 | 6.40059 | 1.14345 | 144.266 | 3.32812 |
| sklearn_1t | 989 | 0.302583 | 0.298 | 0.308375 | 0.250434 | 82.5973 | 6.42272 | 1.06163 | 144.312 | 3.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.320486 | 0.320972 |
| cpu_ms | 0.235353 | 0.205933 |
| minstructions | 0.467426 | 0.469043 |
| peak_rss_mib | 16.0017 | 16.0069 |
| work_rss_mib | 3.27692 | 3.07692 |
