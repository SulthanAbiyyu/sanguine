---
schema: sanguine-bench/v1
case: export_text
module: tree
features: tree.export_text
workload: the tree of 20000 rows and 20 columns with at least 20 rows per leaf
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 27
heap_bytes_per_run: 4705888
---

# export_text

the tree of 20000 rows and 20 columns with at least 20 rows per leaf

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 980 | 0.306084 | 0.282958 | 0.312875 | 0.302048 | 98.5938 | 5.50478 | 1.22904 | 21.0938 | 0.5625 |
| sklearn | 73 | 4.10037 | 4.04204 | 4.19017 | 3.25007 | 78.9664 | 88.6173 | 14.5279 | 159.891 | 6.28125 |
| sklearn_1t | 73 | 4.09171 | 4.04429 | 4.25733 | 3.44651 | 83.6713 | 88.3665 | 14.7277 | 159.859 | 6.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.3962 | 13.3679 |
| cpu_ms | 10.7601 | 11.4105 |
| minstructions | 16.0982 | 16.0527 |
| peak_rss_mib | 7.58 | 7.57852 |
| work_rss_mib | 11.1667 | 11.1389 |
