---
schema: sanguine-bench/v1
case: sparse_shuffle
module: utils
features: utils.shuffle
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 32
heap_bytes_per_run: 17054384
---

# sparse_shuffle

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 306 | 0.920687 | 0.88925 | 1.17379 | 0.981153 | 99.9011 | 8.16737 | 3.798 | 52.2031 | 7.84375 |
| sklearn | 459 | 0.640167 | 0.628 | 0.694208 | 0.551354 | 84.2296 | 8.00096 | 2.37415 | 183.609 | 0.046875 |
| sklearn_1t | 456 | 0.64975 | 0.638042 | 0.673791 | 0.568153 | 86.3549 | 8.02659 | 2.42318 | 183.703 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.695314 | 0.705723 |
| cpu_ms | 0.561945 | 0.579067 |
| minstructions | 0.979625 | 0.982763 |
| peak_rss_mib | 3.51721 | 3.51901 |
| work_rss_mib | 0.0059761 | 0 |
