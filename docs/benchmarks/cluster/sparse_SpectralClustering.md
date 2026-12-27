---
schema: sanguine-bench/v1
case: sparse_SpectralClustering
module: cluster
features: cluster.SpectralClustering
workload: 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 11385
heap_bytes_per_run: 160432336
---

# sparse_SpectralClustering

2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 85.351 | 85.1068 | 90.2517 | 499.02 | 577.085 | 2130.81 | 1631.03 | 84.4375 | 74.7656 |
| sklearn | 5 | 655.922 | 505.403 | 661.194 | 2479.14 | 402.436 | 23410.7 | 6798.14 | 273.031 | 133.141 |
| sklearn_1t | 5 | 420.535 | 418.402 | 479.254 | 455.284 | 105.196 | 3107.85 | 1504.36 | 271.578 | 131.594 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.685 | 4.92712 |
| cpu_ms | 4.96802 | 0.912357 |
| minstructions | 10.9868 | 1.45853 |
| peak_rss_mib | 3.23353 | 3.21632 |
| work_rss_mib | 1.78077 | 1.76008 |
