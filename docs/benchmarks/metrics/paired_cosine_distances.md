---
schema: sanguine-bench/v1
case: paired_cosine_distances
module: metrics
features: metrics.pairwise.paired_cosine_distances
workload: 20000 row pairs, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 4.43e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 160008
---

# paired_cosine_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1353 | 0.222667 | 0.19275 | 0.232375 | 0.609229 | 274.939 | 15.5109 | 2.06856 | 8.98438 | 0.953125 |
| sklearn | 320 | 0.933208 | 0.918958 | 0.962417 | 0.857804 | 91.4973 | 19.1897 | 3.46066 | 147.281 | 6.51562 |
| sklearn_1t | 320 | 0.933937 | 0.918292 | 0.968625 | 0.788704 | 84.1003 | 19.4569 | 3.40355 | 147.297 | 6.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.19105 | 4.19432 |
| cpu_ms | 1.40802 | 1.29459 |
| minstructions | 1.23718 | 1.2544 |
| peak_rss_mib | 16.393 | 16.3948 |
| work_rss_mib | 6.83607 | 6.59016 |
