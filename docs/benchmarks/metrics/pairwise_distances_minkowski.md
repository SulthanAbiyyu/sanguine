---
schema: sanguine-bench/v1
case: pairwise_distances_minkowski
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.78e-15
max_rel_error: 4.34e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_distances_minkowski

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 18 | 16.9209 | 16.622 | 17.9622 | 161.56 | 943.094 | 1840.73 | 529.674 | 18.0781 | 15.875 |
| sklearn | 5 | 105.24 | 104.749 | 115.128 | 91.094 | 84.9146 | 2981.33 | 378.955 | 150.281 | 14.5625 |
| sklearn_1t | 5 | 103.313 | 103.11 | 104.232 | 92.5652 | 89.3683 | 2995.48 | 389.573 | 150.797 | 15.5156 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.21952 | 6.10562 |
| cpu_ms | 0.563842 | 0.572948 |
| minstructions | 1.61964 | 1.62733 |
| peak_rss_mib | 8.31288 | 8.3414 |
| work_rss_mib | 0.917323 | 0.977362 |
