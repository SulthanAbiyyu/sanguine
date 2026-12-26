---
schema: sanguine-bench/v1
case: inplace_column_scale
module: utils
features: utils.sparsefuncs.inplace_column_scale, utils.sparsefuncs.inplace_csr_column_scale
workload: 100000 rows with 20 values each, 1000 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 14
heap_bytes_per_run: 524392
---

# inplace_column_scale

100000 rows with 20 values each, 1000 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 863 | 0.338375 | 0.304292 | 0.420166 | 2.55725 | 735.453 | 18.6635 | 8.42074 | 54.0312 | 1.10938 |
| sklearn | 72 | 4.1525 | 4.10529 | 4.33817 | 3.30203 | 78.878 | 65.6545 | 14.6958 | 225.547 | 0 |
| sklearn_1t | 72 | 4.19273 | 4.12183 | 4.3765 | 5.22114 | 123.739 | 66.6733 | 19.6015 | 226.234 | 0.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.2719 | 12.3908 |
| cpu_ms | 1.29124 | 2.0417 |
| minstructions | 3.51779 | 3.57238 |
| peak_rss_mib | 4.17438 | 4.1871 |
| work_rss_mib | 0 | 0.394366 |
