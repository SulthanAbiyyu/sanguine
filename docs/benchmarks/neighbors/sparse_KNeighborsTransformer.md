---
schema: sanguine-bench/v1
case: sparse_KNeighborsTransformer
module: neighbors
features: neighbors.KNeighborsTransformer
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.55e-15
max_rel_error: 2.02e-16
heap_allocs_per_run: 1361
heap_bytes_per_run: 28905848
---

# sparse_KNeighborsTransformer

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 24 | 11.9927 | 11.2035 | 14.9969 | 101.688 | 791.678 | 1547.6 | 331.034 | 20.6719 | 10.2969 |
| sklearn | 5 | 280.463 | 269.665 | 285.7 | 280.101 | 100.739 | 1587.18 | 1114.04 | 690.391 | 550.109 |
| sklearn_1t | 5 | 268.037 | 265.643 | 275.296 | 273.658 | 101.559 | 1585.04 | 1101.67 | 690.359 | 550.031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 23.3861 | 22.3499 |
| cpu_ms | 2.75451 | 2.69115 |
| minstructions | 1.02557 | 1.02419 |
| peak_rss_mib | 33.3976 | 33.3961 |
| work_rss_mib | 53.4249 | 53.4173 |
