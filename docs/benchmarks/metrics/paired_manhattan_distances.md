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
heap_allocs_per_run: 14
heap_bytes_per_run: 524392
---

# paired_manhattan_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 868 | 0.344479 | 0.339125 | 0.354209 | 0.344623 | 99.7299 | 10.0645 | 1.39269 | 8.53125 | 0.703125 |
| sklearn | 739 | 0.403666 | 0.397208 | 0.419042 | 0.339086 | 83.5148 | 9.30317 | 1.47371 | 145.906 | 6.14062 |
| sklearn_1t | 683 | 0.410917 | 0.39525 | 0.544666 | 0.360244 | 82.03 | 9.44096 | 1.51034 | 146.016 | 6.45312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.17182 | 1.19287 |
| cpu_ms | 0.983936 | 1.04533 |
| minstructions | 0.924357 | 0.938049 |
| peak_rss_mib | 17.1026 | 17.1154 |
| work_rss_mib | 8.73333 | 9.17778 |
