---
schema: sanguine-bench/v1
case: sparse_SpectralCoclustering
module: cluster
features: cluster.SpectralCoclustering
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 11274
heap_bytes_per_run: 597184824
---

# sparse_SpectralCoclustering

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 82.1746 | 81.1921 | 98.4148 | 227.149 | 265.063 | 3257.17 | 764.122 | 62.4375 | 24.2031 |
| sklearn | 5 | 180.534 | 174.015 | 183.801 | 1480.32 | 826.364 | 18645.3 | 4766.17 | 189.469 | 15.1719 |
| sklearn_1t | 5 | 147.631 | 145.734 | 151.679 | 136.993 | 92.364 | 3007.17 | 561.033 | 186.469 | 12.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.19696 | 1.79656 |
| cpu_ms | 6.51697 | 0.603099 |
| minstructions | 5.72439 | 0.923245 |
| peak_rss_mib | 3.03453 | 2.98649 |
| work_rss_mib | 0.626856 | 0.506133 |
