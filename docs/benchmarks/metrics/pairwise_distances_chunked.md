---
schema: sanguine-bench/v1
case: pairwise_distances_chunked
module: metrics
features: metrics.pairwise_distances_chunked
workload: Row sums of 1000 by 1000 distances, 100 rows at a time
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.82e-12
max_rel_error: 3.23e-16
heap_allocs_per_run: 11
heap_bytes_per_run: 977744
---

# pairwise_distances_chunked

Row sums of 1000 by 1000 distances, 100 rows at a time

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 123 | 2.44992 | 2.44071 | 2.46088 | 2.44965 | 99.9402 | 39.4945 | 9.89403 | 3.14062 | 1.14062 |
| sklearn | 123 | 2.44858 | 2.404 | 2.5145 | 1.88898 | 76.9273 | 37.4722 | 8.2432 | 133.906 | 0 |
| sklearn_1t | 123 | 2.44037 | 2.40183 | 2.48196 | 1.98662 | 81.3317 | 36.9477 | 8.49628 | 133.859 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.999455 | 0.996105 |
| cpu_ms | 0.77112 | 0.81098 |
| minstructions | 0.948794 | 0.935513 |
| peak_rss_mib | 42.6368 | 42.6219 |
| work_rss_mib | 0 | 0 |
