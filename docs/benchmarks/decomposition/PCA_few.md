---
schema: sanguine-bench/v1
case: PCA_few
module: decomposition
features: decomposition.PCA
workload: 20000 rows, 60 columns, 5 directions, fit and transform
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 9.95e-14
max_rel_error: 1.94e-14
heap_allocs_per_run: 443
heap_bytes_per_run: 2188584
---

# PCA_few

20000 rows, 60 columns, 5 directions, fit and transform

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 384 | 0.77998 | 0.673208 | 0.912333 | 1.07503 | 137.507 | 14.4951 | 3.62035 | 23.5469 | 7.375 |
| sklearn | 199 | 1.49675 | 1.47233 | 1.6075 | 1.26832 | 83.8716 | 26.4659 | 4.77121 | 168.203 | 0 |
| sklearn_1t | 198 | 1.49925 | 1.47046 | 1.63904 | 1.08111 | 71.1937 | 26.6902 | 4.66274 | 168.344 | 0.078125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.91896 | 1.92217 |
| cpu_ms | 1.1798 | 1.00566 |
| minstructions | 1.82585 | 1.84133 |
| peak_rss_mib | 7.14333 | 7.1493 |
| work_rss_mib | 0 | 0.0105932 |
