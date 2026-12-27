---
schema: sanguine-bench/v1
case: OneClassSVM
module: svm
features: svm.OneClassSVM
workload: 4000 rows, 10 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 1.07e-07
max_rel_error: 4.79e-09
heap_allocs_per_run: 1061
heap_bytes_per_run: 29994016
---

# OneClassSVM

4000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.209 | 11.564 | 13.3693 | 19.1196 | 156.35 | 349.169 | 70.9726 | 36.7188 | 29.875 |
| sklearn | 5 | 70.4788 | 69.3335 | 72.6683 | 66.0798 | 93.4861 | 2002.38 | 274.02 | 150.859 | 13.1875 |
| sklearn_1t | 5 | 72.0182 | 69.571 | 73.2093 | 61.0987 | 85.1939 | 2102.54 | 257.067 | 150.688 | 13.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.77269 | 5.89878 |
| cpu_ms | 3.45613 | 3.19561 |
| minstructions | 5.7347 | 6.02155 |
| peak_rss_mib | 4.10851 | 4.10383 |
| work_rss_mib | 0.441423 | 0.439331 |
