---
schema: sanguine-bench/v1
case: CCA
module: cross_decomposition
features: cross_decomposition.CCA
workload: 20000 rows, 50 and 10 columns, 3 directions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 6.79e-15
max_rel_error: 6.79e-15
heap_allocs_per_run: 1362
heap_bytes_per_run: 58950752
---

# CCA

20000 rows, 50 and 10 columns, 3 directions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 42 | 7.40935 | 6.41417 | 7.91229 | 9.71744 | 133.513 | 134.945 | 35.9489 | 64.2344 | 47.875 |
| sklearn | 5 | 83.2912 | 82.3703 | 84.4872 | 142.401 | 170.593 | 1068.86 | 485.758 | 216.156 | 47.9688 |
| sklearn_1t | 5 | 87.3222 | 87.1805 | 87.7585 | 74.1892 | 84.876 | 873.487 | 293.947 | 215.531 | 47.5938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.2414 | 11.7854 |
| cpu_ms | 14.6541 | 7.63464 |
| minstructions | 7.92067 | 6.4729 |
| peak_rss_mib | 3.36512 | 3.35539 |
| work_rss_mib | 1.00196 | 0.994125 |
