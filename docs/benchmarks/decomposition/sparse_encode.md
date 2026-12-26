---
schema: sanguine-bench/v1
case: sparse_encode
module: decomposition
features: decomposition.sparse_encode
workload: 2000 rows, 64 columns, 50 words, lasso by angles
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.11e-15
max_rel_error: 8.43e-16
heap_allocs_per_run: 9195
heap_bytes_per_run: 10639632
---

# sparse_encode

2000 rows, 64 columns, 50 words, lasso by angles

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 222 | 1.33975 | 1.30433 | 1.43225 | 9.92711 | 732.477 | 110.776 | 33.1277 | 14.25 | 4.96875 |
| sklearn | 5 | 225.034 | 222.965 | 227.103 | 212.855 | 94.6169 | 3881.9 | 875.232 | 152.016 | 0.515625 |
| sklearn_1t | 5 | 224.737 | 223.889 | 229.313 | 215.934 | 95.7465 | 3889.52 | 881.66 | 152.281 | 1.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 167.967 | 167.746 |
| cpu_ms | 21.4418 | 21.752 |
| minstructions | 35.0427 | 35.1115 |
| peak_rss_mib | 10.6678 | 10.6864 |
| work_rss_mib | 0.103774 | 0.301887 |
