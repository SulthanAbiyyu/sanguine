---
schema: sanguine-bench/v1
case: ward_tree
module: cluster
features: cluster.ward_tree
workload: 3000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.07e-14
max_rel_error: 1.12e-15
heap_allocs_per_run: 161
heap_bytes_per_run: 73407568
---

# ward_tree

3000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 13 | 23.4137 | 23.1128 | 26.865 | 37.1313 | 156.255 | 516.119 | 137.277 | 76.5156 | 70.0781 |
| sklearn | 7 | 48.5153 | 48.1878 | 49.1228 | 51.263 | 105.401 | 1032.18 | 194.587 | 223.812 | 73.7969 |
| sklearn_1t | 7 | 48.3647 | 48.1472 | 48.4936 | 43.2211 | 89.3808 | 1030.08 | 185.423 | 223.672 | 73.7188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.07209 | 2.06566 |
| cpu_ms | 1.38059 | 1.16401 |
| minstructions | 1.99989 | 1.99582 |
| peak_rss_mib | 2.92506 | 2.92322 |
| work_rss_mib | 1.05307 | 1.05195 |
