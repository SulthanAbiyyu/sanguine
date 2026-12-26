---
schema: sanguine-bench/v1
case: SparseCoder
module: decomposition
features: decomposition.SparseCoder
workload: 5000 rows, 64 columns, 50 words, matching pursuit
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.11e-15
max_rel_error: 7.29e-16
heap_allocs_per_run: 52178
heap_bytes_per_run: 35936896
---

# SparseCoder

5000 rows, 64 columns, 50 words, matching pursuit

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 132 | 2.25929 | 2.20371 | 2.47775 | 14.5097 | 634.759 | 230.223 | 49.0439 | 23.5312 | 8.21875 |
| sklearn | 5 | 237.796 | 236.812 | 258.085 | 227.124 | 93.8054 | 4556.64 | 929.831 | 160.391 | 2.60938 |
| sklearn_1t | 5 | 238.629 | 237.046 | 239.197 | 220.805 | 92.5967 | 4567.43 | 915.229 | 160.391 | 2.21875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 105.253 | 105.621 |
| cpu_ms | 15.6533 | 15.2178 |
| minstructions | 19.7923 | 19.8392 |
| peak_rss_mib | 6.81607 | 6.81607 |
| work_rss_mib | 0.31749 | 0.269962 |
