---
schema: sanguine-bench/v1
case: sort_graph_by_row_values
module: neighbors
features: neighbors.sort_graph_by_row_values
workload: 20000 rows, 3 columns, radius 0.2
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 7.49e-16
max_rel_error: 7.49e-16
heap_allocs_per_run: 55440
heap_bytes_per_run: 20390920
---

# sort_graph_by_row_values

20000 rows, 3 columns, radius 0.2

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 48 | 6.25937 | 6.14504 | 6.42729 | 6.2271 | 99.0617 | 74.5749 | 25.2643 | 43.1406 | 5.40625 |
| sklearn | 11 | 29.1018 | 28.9314 | 29.5551 | 23.1314 | 79.2966 | 602.934 | 102.616 | 173.703 | 6.73438 |
| sklearn_1t | 11 | 28.9513 | 28.6403 | 29.4255 | 27.9291 | 96.4532 | 596.33 | 112.121 | 174.172 | 7.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.64932 | 4.62528 |
| cpu_ms | 3.71464 | 4.48509 |
| minstructions | 8.08495 | 7.9964 |
| peak_rss_mib | 4.02644 | 4.03731 |
| work_rss_mib | 1.24566 | 1.3526 |
