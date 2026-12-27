---
schema: sanguine-bench/v1
case: sparse_Isomap
module: manifold
features: manifold.Isomap
workload: 1000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.17e-13
max_rel_error: 2.89e-14
heap_allocs_per_run: 5490
heap_bytes_per_run: 32033824
---

# sparse_Isomap

1000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.6228 | 17.2297 | 24.1016 | 127.364 | 638.17 | 778.723 | 354.889 | 30.3281 | 22.1562 |
| sklearn | 5 | 172.188 | 164.528 | 187.003 | 234.962 | 133.98 | 1013.38 | 411.805 | 161.5 | 24.0625 |
| sklearn_1t | 5 | 146.339 | 143.288 | 151.397 | 194.002 | 132.137 | 1025.59 | 430.473 | 161.75 | 24.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.77489 | 7.45759 |
| cpu_ms | 1.84481 | 1.52321 |
| minstructions | 1.30134 | 1.31701 |
| peak_rss_mib | 5.32509 | 5.33333 |
| work_rss_mib | 1.08604 | 1.09661 |
