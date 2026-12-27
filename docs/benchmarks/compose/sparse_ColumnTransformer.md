---
schema: sanguine-bench/v1
case: sparse_ColumnTransformer
module: compose
features: compose.ColumnTransformer
workload: 50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Binarizer
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 161
heap_bytes_per_run: 299453840
---

# sparse_ColumnTransformer

50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Binarizer

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 21 | 14.3622 | 14.1137 | 16.0862 | 14.7505 | 100.585 | 383.764 | 58.1428 | 195.953 | 81.7656 |
| sklearn | 17 | 17.8145 | 17.6612 | 19.5795 | 15.7878 | 87.53 | 350.828 | 66.4309 | 329.734 | 77.5156 |
| sklearn_1t | 17 | 17.7998 | 17.663 | 19.4406 | 16.4382 | 91.7804 | 347.988 | 68.0582 | 329.75 | 77.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.24038 | 1.23935 |
| cpu_ms | 1.07033 | 1.11442 |
| minstructions | 0.914176 | 0.906776 |
| peak_rss_mib | 1.68272 | 1.6828 |
| work_rss_mib | 0.948022 | 0.947831 |
