---
schema: sanguine-bench/v1
case: sparse_QuantileTransformer
module: preprocessing
features: preprocessing.QuantileTransformer
workload: 10000 rows, 500 columns, 50 values a row, 100 quantiles
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 6133
heap_bytes_per_run: 50620264
---

# sparse_QuantileTransformer

10000 rows, 500 columns, 50 values a row, 100 quantiles

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.7263 | 20.4775 | 23.8122 | 21.0567 | 99.5783 | 265.947 | 83.4064 | 37.7031 | 12.6875 |
| sklearn | 5 | 68.0083 | 67.7299 | 68.1035 | 60.5493 | 89.0789 | 1069.93 | 253.021 | 164.172 | 3.01562 |
| sklearn_1t | 5 | 68.0412 | 67.9682 | 71.5715 | 60.5725 | 87.5826 | 1063.26 | 254.637 | 164.031 | 2.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.28126 | 3.28285 |
| cpu_ms | 2.87554 | 2.87664 |
| minstructions | 4.02308 | 3.99801 |
| peak_rss_mib | 4.35433 | 4.3506 |
| work_rss_mib | 0.237685 | 0.211823 |
