---
schema: sanguine-bench/v1
case: sparse_HuberRegressor
module: linear_model
features: linear_model.HuberRegressor
workload: 5000 rows, 200 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.001
max_abs_error: 0.000199
max_rel_error: 0.000141
heap_allocs_per_run: 2359
heap_bytes_per_run: 19962696
---

# sparse_HuberRegressor

5000 rows, 200 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 91 | 3.29821 | 3.23358 | 3.362 | 3.46748 | 105.128 | 62.3977 | 13.1857 | 14.1562 | 4.32812 |
| sklearn | 24 | 12.895 | 12.703 | 13.1678 | 11.4217 | 88.4298 | 218.899 | 47.1034 | 141.047 | 1.29688 |
| sklearn_1t | 24 | 12.8453 | 12.6509 | 13.0923 | 11.1202 | 86.5389 | 218.002 | 46.3513 | 141.188 | 1.39062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.90969 | 3.89463 |
| cpu_ms | 3.29396 | 3.207 |
| minstructions | 3.50813 | 3.49375 |
| peak_rss_mib | 9.96358 | 9.97351 |
| work_rss_mib | 0.299639 | 0.3213 |
