---
schema: sanguine-bench/v1
case: BisectingKMeans
module: cluster
features: cluster.BisectingKMeans
workload: 100000 rows, 20 columns, 8 clusters
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 9.31e-10
max_rel_error: 4.66e-16
heap_allocs_per_run: 1363
heap_bytes_per_run: 129651464
---

# BisectingKMeans

100000 rows, 20 columns, 8 clusters

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.7432 | 20.4575 | 21.1112 | 60.1281 | 289.146 | 664.716 | 204.422 | 79.9844 | 58.4688 |
| sklearn | 11 | 27.46 | 26.1315 | 28.7741 | 294.595 | 1072.11 | 3457.94 | 950.15 | 208.109 | 13.3125 |
| sklearn_1t | 9 | 34.3978 | 33.6231 | 34.7178 | 27.5474 | 80.3467 | 449.452 | 107.456 | 204.875 | 10 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.3238 | 1.65827 |
| cpu_ms | 4.89947 | 0.458145 |
| minstructions | 5.20214 | 0.676157 |
| peak_rss_mib | 2.60188 | 2.56144 |
| work_rss_mib | 0.227686 | 0.171032 |
