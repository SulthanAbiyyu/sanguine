---
schema: sanguine-bench/v1
case: pairwise_distances
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 8.88e-16
max_rel_error: 3.49e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_distances

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 687 | 0.432042 | 0.396375 | 0.465417 | 3.30146 | 755.592 | 40.8754 | 10.5212 | 18.2656 | 16.0781 |
| sklearn | 79 | 3.81846 | 3.71879 | 3.86367 | 3.54026 | 92.7751 | 127.413 | 14.6374 | 151.266 | 16.25 |
| sklearn_1t | 79 | 3.80942 | 3.71787 | 3.90462 | 3.35234 | 87.6853 | 128.433 | 14.3344 | 150.219 | 15.1719 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.83816 | 8.81724 |
| cpu_ms | 1.07233 | 1.01541 |
| minstructions | 3.11711 | 3.14206 |
| peak_rss_mib | 8.28144 | 8.22412 |
| work_rss_mib | 1.01069 | 0.943635 |
