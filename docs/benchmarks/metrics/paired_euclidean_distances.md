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
| sanguine | 1621 | 0.189083 | 0.151583 | 0.194792 | 0.385528 | 208.547 | 9.79846 | 1.3149 | 8.95312 | 0.953125 |
| sklearn | 996 | 0.299292 | 0.293291 | 0.312791 | 0.260267 | 86.4078 | 6.52857 | 1.05593 | 143.953 | 3.09375 |
| sklearn_1t | 995 | 0.299792 | 0.293125 | 0.312708 | 0.235182 | 78.0059 | 6.42789 | 1.03105 | 144.234 | 3.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.58286 | 1.5855 |
| cpu_ms | 0.675092 | 0.610025 |
| minstructions | 0.666286 | 0.656011 |
| peak_rss_mib | 16.0785 | 16.1099 |
| work_rss_mib | 3.2459 | 3.18033 |
