---
schema: sanguine-bench/v1
case: pairwise_distances_argmin_min
module: metrics
features: metrics.pairwise_distances_argmin_min
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.78e-15
max_rel_error: 5.42e-16
heap_allocs_per_run: 4
heap_bytes_per_run: 193312
---

# pairwise_distances_argmin_min

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 186 | 1.61435 | 1.60496 | 1.65512 | 1.61466 | 99.6411 | 36.1969 | 6.52869 | 2.32812 | 0.34375 |
| sklearn | 218 | 1.36954 | 0.973208 | 1.70271 | 14.3082 | 1040.33 | 173.321 | 46.8014 | 137.297 | 3.67188 |
| sklearn_1t | 238 | 1.2599 | 1.22454 | 1.293 | 1.08405 | 85.7691 | 21.3714 | 4.46859 | 133.797 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.848353 | 0.780433 |
| cpu_ms | 8.8614 | 0.671376 |
| minstructions | 4.78828 | 0.590421 |
| peak_rss_mib | 58.9732 | 57.4698 |
| work_rss_mib | 10.6818 | 0 |
