---
schema: sanguine-bench/v1
case: sparse_l1_min_c
module: svm
features: svm.l1_min_c
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 83
heap_bytes_per_run: 3153952
---

# sparse_l1_min_c

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 98 | 3.14854 | 2.86212 | 3.19217 | 3.06838 | 99.8695 | 60.3968 | 8.20823 | 44.6406 | 0.234375 |
| sklearn | 47 | 6.48325 | 6.35621 | 6.64863 | 3.78548 | 58.2967 | 79.7173 | 21.9557 | 183.297 | 0.65625 |
| sklearn_1t | 45 | 6.61525 | 6.36892 | 7.64192 | 1.62196 | 23.7941 | 78.9527 | 23.9085 | 183.641 | 0.984375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.05913 | 2.10105 |
| cpu_ms | 1.2337 | 0.528603 |
| minstructions | 1.31989 | 1.30723 |
| peak_rss_mib | 4.10606 | 4.11376 |
| work_rss_mib | 2.8 | 4.2 |
