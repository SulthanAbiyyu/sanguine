---
schema: sanguine-bench/v1
case: cosine_similarity
module: metrics
features: metrics.pairwise.cosine_similarity
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 3
heap_bytes_per_run: 8320024
---

# cosine_similarity

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1914 | 0.155167 | 0.15025 | 0.162791 | 0.157422 | 100.441 | 2.59764 | 0.61515 | 22.3906 | 16 |
| sklearn | 1219 | 0.244542 | 0.237375 | 0.252875 | 0.230048 | 93.5436 | 3.63188 | 0.918453 | 150.422 | 15.4531 |
| sklearn_1t | 1227 | 0.242584 | 0.235584 | 0.253875 | 0.22821 | 93.4387 | 3.68271 | 0.927081 | 150.312 | 15.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.57599 | 1.56337 |
| cpu_ms | 1.46134 | 1.44967 |
| minstructions | 1.39815 | 1.41771 |
| peak_rss_mib | 6.71807 | 6.71319 |
| work_rss_mib | 0.96582 | 0.957031 |
