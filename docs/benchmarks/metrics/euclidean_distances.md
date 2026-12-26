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
| sanguine | 207 | 1.43979 | 1.43512 | 1.47454 | 1.45064 | 100.048 | 31.1441 | 5.85396 | 17.6094 | 15.6406 |
| sklearn | 218 | 1.3739 | 1.31088 | 1.42279 | 1.05277 | 76.4398 | 20.0795 | 4.61917 | 149.734 | 15.9844 |
| sklearn_1t | 218 | 1.37702 | 1.31313 | 1.42588 | 0.968356 | 70.1898 | 20.1602 | 4.42012 | 149.734 | 15.2344 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.954232 | 0.956403 |
| cpu_ms | 0.725724 | 0.667535 |
| minstructions | 0.644729 | 0.647318 |
| peak_rss_mib | 8.50311 | 8.50311 |
| work_rss_mib | 1.02198 | 0.974026 |
