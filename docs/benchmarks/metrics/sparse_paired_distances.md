---
schema: sanguine-bench/v1
case: sparse_paired_distances
module: metrics
features: metrics.pairwise.paired_distances
workload: 100000 by 100000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 800008
---

# sparse_paired_distances

100000 by 100000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 22 | 11.4217 | 8.62729 | 24.9578 | 33.6347 | 236.693 | 296.319 | 69.1336 | 482.734 | 2.84375 |
| sklearn | 5 | 150.002 | 78.6639 | 180.236 | 61.4385 | 44.6176 | 408.706 | 96.5211 | 737.141 | 3.82812 |
| sklearn_1t | 5 | 70.9469 | 66.2827 | 183.266 | 78.882 | 85.3699 | 431.192 | 133.697 | 736.844 | 3.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.1331 | 6.21159 |
| cpu_ms | 1.82664 | 2.34525 |
| minstructions | 1.37928 | 1.45516 |
| peak_rss_mib | 1.52701 | 1.5264 |
| work_rss_mib | 1.34615 | 1.18681 |
