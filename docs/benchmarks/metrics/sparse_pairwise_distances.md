---
schema: sanguine-bench/v1
case: sparse_pairwise_distances
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 30
heap_bytes_per_run: 10529152
---

# sparse_pairwise_distances

1000 by 1000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 252 | 1.16133 | 0.907583 | 1.50975 | 3.82047 | 320.214 | 29.7999 | 8.82293 | 29.3438 | 19.2969 |
| sklearn | 5 | 96.5747 | 53.8832 | 144.977 | 417.758 | 427.711 | 1823.23 | 937.676 | 158.062 | 14.1094 |
| sklearn_1t | 5 | 571.71 | 438.273 | 623.804 | 390.015 | 70.3991 | 1617.6 | 847.426 | 158.047 | 13.4688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 83.1585 | 492.287 |
| cpu_ms | 109.347 | 102.085 |
| minstructions | 61.1825 | 54.2819 |
| peak_rss_mib | 5.38658 | 5.38605 |
| work_rss_mib | 0.731174 | 0.697976 |
