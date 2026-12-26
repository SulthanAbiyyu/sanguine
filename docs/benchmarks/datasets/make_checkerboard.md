---
schema: sanguine-bench/v1
case: make_checkerboard
module: datasets
features: datasets.make_checkerboard
workload: 1000 rows, 1000 columns, 25 blocks
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.42e-14
max_rel_error: 2.18e-16
heap_allocs_per_run: 56
heap_bytes_per_run: 24494008
---

# make_checkerboard

1000 rows, 1000 columns, 25 blocks

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 150 | 2.05444 | 1.65442 | 2.2015 | 1.99998 | 99.9485 | 43.0923 | 8.07442 | 29.8125 | 23.7188 |
| sklearn | 36 | 8.43477 | 8.21346 | 9.18608 | 6.60673 | 77.5884 | 167.344 | 28.5234 | 174.031 | 29.2812 |
| sklearn_1t | 35 | 8.50383 | 8.21513 | 9.79787 | 6.50861 | 75.329 | 164.311 | 28.3224 | 175.047 | 30.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.10564 | 4.13925 |
| cpu_ms | 3.3034 | 3.25434 |
| minstructions | 3.88338 | 3.813 |
| peak_rss_mib | 5.83753 | 5.87159 |
| work_rss_mib | 1.23452 | 1.27734 |
