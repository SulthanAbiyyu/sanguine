---
schema: sanguine-bench/v1
case: k_means
module: cluster
features: cluster.k_means
workload: 100000 rows, 20 columns, 8 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 8.88e-15
max_rel_error: 8.88e-15
heap_allocs_per_run: 522
heap_bytes_per_run: 51456904
---

# k_means

100000 rows, 20 columns, 8 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 36 | 8.555 | 8.28996 | 8.75046 | 21.5951 | 252.467 | 261.324 | 74.5289 | 55.8438 | 34.375 |
| sklearn | 19 | 15.9383 | 15.4821 | 16.9473 | 176.294 | 1097.77 | 1908.6 | 572.17 | 220.953 | 26.0312 |
| sklearn_1t | 16 | 19.6904 | 19.0583 | 19.9279 | 14.7915 | 75.435 | 271.672 | 62.4379 | 207.359 | 12.4531 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.86303 | 2.30163 |
| cpu_ms | 8.16358 | 0.684945 |
| minstructions | 7.30359 | 1.0396 |
| peak_rss_mib | 3.95663 | 3.71321 |
| work_rss_mib | 0.757273 | 0.362273 |
