---
schema: sanguine-bench/v1
case: sparse_Birch
module: cluster
features: cluster.Birch
workload: 2000 rows, 1000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3910
heap_bytes_per_run: 320347624
---

# sparse_Birch

2000 rows, 1000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 269.109 | 236.716 | 276.991 | 859.689 | 329.548 | 7641.4 | 2187.05 | 193.234 | 183.516 |
| sklearn | 5 | 895.851 | 793.672 | 1272.19 | 2746 | 292.581 | 20398.5 | 6575.35 | 408.656 | 268.688 |
| sklearn_1t | 5 | 942.164 | 892.759 | 2286.96 | 1578.95 | 121.893 | 9998.12 | 3167.67 | 407 | 267.047 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.32895 | 3.50105 |
| cpu_ms | 3.19417 | 1.83665 |
| minstructions | 2.66947 | 1.30841 |
| peak_rss_mib | 2.11482 | 2.10625 |
| work_rss_mib | 1.46411 | 1.45517 |
