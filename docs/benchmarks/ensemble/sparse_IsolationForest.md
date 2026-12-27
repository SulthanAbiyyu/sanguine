---
schema: sanguine-bench/v1
case: sparse_IsolationForest
module: ensemble
features: ensemble.IsolationForest
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 4422
heap_bytes_per_run: 123958184
---

# sparse_IsolationForest

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 21.0354 | 20.4479 | 23.1829 | 69.8321 | 326.967 | 779.219 | 238.672 | 82 | 43.7344 |
| sklearn | 5 | 109.664 | 109.038 | 120.281 | 100.464 | 90.0274 | 2279.87 | 419.938 | 177.656 | 3.79688 |
| sklearn_1t | 5 | 110.232 | 109.632 | 120.935 | 97.4212 | 86.8459 | 2263.31 | 410.146 | 177.781 | 3.92188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.21331 | 5.2403 |
| cpu_ms | 1.43865 | 1.39508 |
| minstructions | 2.92584 | 2.90459 |
| peak_rss_mib | 2.16654 | 2.16806 |
| work_rss_mib | 0.0868167 | 0.0896749 |
