---
schema: sanguine-bench/v1
case: sparse_SelectFromModel
module: feature_selection
features: feature_selection.SelectFromModel
workload: 10000 rows, 2000 columns, 40 values a row, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0001
max_abs_error: 4.88e-15
max_rel_error: 4e-15
heap_allocs_per_run: 2273
heap_bytes_per_run: 7450208
---

# sparse_SelectFromModel

10000 rows, 2000 columns, 40 values a row, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 28 | 10.5137 | 10.1283 | 11.6272 | 10.6622 | 99.1633 | 322.676 | 41.0885 | 22.5312 | 0.46875 |
| sklearn | 21 | 14.6947 | 14.5087 | 15.0992 | 13.004 | 88.0604 | 297.233 | 53.316 | 159.406 | 1.92188 |
| sklearn_1t | 21 | 14.6988 | 14.555 | 14.8085 | 12.7986 | 87.0913 | 295.516 | 52.7622 | 159.312 | 1.82812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.39767 | 1.39806 |
| cpu_ms | 1.21963 | 1.20037 |
| minstructions | 0.921151 | 0.915829 |
| peak_rss_mib | 7.0749 | 7.07074 |
| work_rss_mib | 4.1 | 3.9 |
