---
schema: sanguine-bench/v1
case: nan_euclidean_distances
module: metrics
features: metrics.pairwise.nan_euclidean_distances
workload: 1000 by 1000 rows, 20 columns, 1 in 7 missing
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.78e-15
max_rel_error: 3.76e-16
heap_allocs_per_run: 37
heap_bytes_per_run: 9281576
---

# nan_euclidean_distances

1000 by 1000 rows, 20 columns, 1 in 7 missing

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 267 | 1.11596 | 1.05979 | 1.20354 | 9.90975 | 879.32 | 113.951 | 31.8596 | 18.6719 | 16.4844 |
| sklearn | 86 | 3.43852 | 3.30963 | 3.82642 | 2.74833 | 78.7662 | 56.5576 | 12.2315 | 158.969 | 23.2188 |
| sklearn_1t | 88 | 3.381 | 3.27696 | 3.60308 | 2.60878 | 76.4512 | 55.9512 | 11.7398 | 158.156 | 22.8594 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.08123 | 3.02968 |
| cpu_ms | 0.277336 | 0.263253 |
| minstructions | 0.496332 | 0.49101 |
| peak_rss_mib | 8.51381 | 8.47029 |
| work_rss_mib | 1.40853 | 1.38673 |
