---
schema: sanguine-bench/v1
case: make_biclusters
module: datasets
features: datasets.make_biclusters
workload: 1000 rows, 1000 columns, 5 blocks
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.42e-14
max_rel_error: 2.21e-16
heap_allocs_per_run: 53
heap_bytes_per_run: 24173336
---

# make_biclusters

1000 rows, 1000 columns, 5 blocks

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 296 | 1.00348 | 0.995458 | 1.05046 | 1.01775 | 100.146 | 24.2001 | 4.11403 | 29.5469 | 23.4375 |
| sklearn | 112 | 2.66544 | 2.59367 | 2.78171 | 1.97718 | 73.7305 | 41.9618 | 8.94253 | 174.016 | 29.2656 |
| sklearn_1t | 109 | 2.73225 | 2.59629 | 2.96513 | 2.36434 | 85.7734 | 41.9245 | 10.2356 | 174.734 | 29.9062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.6562 | 2.72278 |
| cpu_ms | 1.9427 | 2.32311 |
| minstructions | 1.73395 | 1.73241 |
| peak_rss_mib | 5.88948 | 5.9138 |
| work_rss_mib | 1.24867 | 1.276 |
