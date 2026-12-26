---
schema: sanguine-bench/v1
case: PLSRegression
module: cross_decomposition
features: cross_decomposition.PLSRegression
workload: 20000 rows, 50 and 10 columns, 3 directions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 5.07e-16
max_rel_error: 5.07e-16
heap_allocs_per_run: 230
heap_bytes_per_run: 19737544
---

# PLSRegression

20000 rows, 50 and 10 columns, 3 directions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 126 | 2.38248 | 2.28858 | 2.48575 | 4.26389 | 178.008 | 66.8776 | 15.0353 | 36.2812 | 19.875 |
| sklearn | 25 | 12.2365 | 12.1224 | 12.3423 | 9.621 | 78.6156 | 154.146 | 39.224 | 177.062 | 9.3125 |
| sklearn_1t | 25 | 12.2865 | 12.1936 | 12.6728 | 10.1656 | 82.4317 | 150.643 | 40.9117 | 177.125 | 9.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.13604 | 5.15704 |
| cpu_ms | 2.25639 | 2.38412 |
| minstructions | 2.3049 | 2.25252 |
| peak_rss_mib | 4.88028 | 4.882 |
| work_rss_mib | 0.468553 | 0.470126 |
