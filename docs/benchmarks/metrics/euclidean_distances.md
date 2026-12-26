---
schema: sanguine-bench/v1
case: euclidean_distances
module: metrics
features: metrics.pairwise.euclidean_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.78e-15
max_rel_error: 2.97e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# euclidean_distances

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 834 | 0.357229 | 0.338709 | 0.381959 | 2.62407 | 728.941 | 31.4914 | 8.1649 | 18.2656 | 16.0625 |
| sklearn | 219 | 1.37175 | 1.313 | 1.415 | 1.26366 | 91.8867 | 20.5725 | 5.11528 | 150.484 | 15.2344 |
| sklearn_1t | 220 | 1.3685 | 1.30587 | 1.38425 | 1.16315 | 85.0783 | 20.2916 | 5.00056 | 150.469 | 15.2031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.83997 | 3.83088 |
| cpu_ms | 0.481565 | 0.443262 |
| minstructions | 0.653276 | 0.644354 |
| peak_rss_mib | 8.23867 | 8.23781 |
| work_rss_mib | 0.948444 | 0.946498 |
