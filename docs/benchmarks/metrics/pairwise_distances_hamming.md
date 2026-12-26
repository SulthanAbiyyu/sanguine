---
schema: sanguine-bench/v1
case: pairwise_distances_hamming
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_distances_hamming

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 678 | 0.435959 | 0.410041 | 0.48625 | 3.35054 | 757.178 | 41.3784 | 10.6127 | 18.2031 | 16.0156 |
| sklearn | 56 | 5.36244 | 5.34804 | 5.48721 | 4.37458 | 81.2703 | 149.917 | 18.7135 | 150.078 | 14.4844 |
| sklearn_1t | 56 | 5.37383 | 5.35612 | 5.49604 | 4.68995 | 86.9375 | 150.793 | 19.798 | 150.656 | 14.8594 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.3003 | 12.3265 |
| cpu_ms | 1.30563 | 1.39976 |
| minstructions | 3.62307 | 3.64426 |
| peak_rss_mib | 8.24464 | 8.27639 |
| work_rss_mib | 0.90439 | 0.927805 |
