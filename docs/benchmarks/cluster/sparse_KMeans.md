---
schema: sanguine-bench/v1
case: sparse_KMeans
module: cluster
features: cluster.KMeans
workload: 50000 rows, 2000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.73e-09
max_rel_error: 1.87e-16
heap_allocs_per_run: 594
heap_bytes_per_run: 24599700
---

# sparse_KMeans

50000 rows, 2000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 39.227 | 33.2763 | 42.8587 | 224.062 | 578.763 | 2481.09 | 635.261 | 191.734 | 77.5938 |
| sklearn | 5 | 114.731 | 101.424 | 125.838 | 1164.27 | 1024.34 | 9271.18 | 2872.21 | 258.484 | 7.5625 |
| sklearn_1t | 5 | 228.586 | 225.491 | 240.476 | 264.132 | 114.322 | 3822.18 | 882.801 | 255.688 | 4.89062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.92479 | 5.82727 |
| cpu_ms | 5.19619 | 1.17883 |
| minstructions | 3.73673 | 1.54052 |
| peak_rss_mib | 1.34814 | 1.33355 |
| work_rss_mib | 0.0974627 | 0.0630286 |
