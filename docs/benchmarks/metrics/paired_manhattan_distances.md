---
schema: sanguine-bench/v1
case: paired_manhattan_distances
module: metrics
features: metrics.pairwise.paired_manhattan_distances
workload: 20000 row pairs, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.07e-14
max_rel_error: 5.24e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 160008
---

# paired_manhattan_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 322 | 0.883583 | 0.817208 | 1.17188 | 1.19857 | 128.447 | 13.4054 | 4.35089 | 8.82812 | 0.8125 |
| sklearn | 731 | 0.407041 | 0.398 | 0.423208 | 0.361739 | 88.116 | 9.51823 | 1.53353 | 146.969 | 5.96875 |
| sklearn_1t | 704 | 0.410583 | 0.397167 | 0.463041 | 0.389736 | 91.5254 | 9.35298 | 1.63002 | 147.281 | 6.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.460671 | 0.46468 |
| cpu_ms | 0.301809 | 0.325168 |
| minstructions | 0.710032 | 0.697705 |
| peak_rss_mib | 16.6478 | 16.6832 |
| work_rss_mib | 7.34615 | 7.73077 |
