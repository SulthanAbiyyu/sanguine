---
schema: sanguine-bench/v1
case: MinCovDet
module: covariance
features: covariance.MinCovDet
workload: 2000 rows, 10 columns, a tenth of the rows far away
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.53e-13
max_rel_error: 6.31e-15
heap_allocs_per_run: 27779
heap_bytes_per_run: 41723616
---

# MinCovDet

2000 rows, 10 columns, a tenth of the rows far away

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 38 | 8.06683 | 7.87367 | 8.26654 | 52.1579 | 646.561 | 725.504 | 172.834 | 17.3594 | 10.9844 |
| sklearn | 5 | 192.487 | 191.751 | 196.242 | 181.397 | 93.7212 | 2590.86 | 684.977 | 151.516 | 1.42188 |
| sklearn_1t | 5 | 194.073 | 189.997 | 195.411 | 180.913 | 93.4756 | 2584.02 | 682.154 | 151.344 | 1.39062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 23.8615 | 24.0581 |
| cpu_ms | 3.47784 | 3.46856 |
| minstructions | 3.57112 | 3.5617 |
| peak_rss_mib | 8.72817 | 8.71827 |
| work_rss_mib | 0.129445 | 0.1266 |
