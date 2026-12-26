---
schema: sanguine-bench/v1
case: LinearSVR
module: svm
features: svm.LinearSVR
workload: 20000 rows, 50 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.04e-15
max_rel_error: 1.04e-15
heap_allocs_per_run: 20093
heap_bytes_per_run: 21878992
---

# LinearSVR

20000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 335.252 | 334.393 | 337.812 | 335.219 | 99.8621 | 7011.26 | 1352.63 | 23.3281 | 8.92188 |
| sklearn | 5 | 670.925 | 661.306 | 796.417 | 686.055 | 96.9329 | 7318.63 | 2764.94 | 177.281 | 16.0781 |
| sklearn_1t | 5 | 645.187 | 642.634 | 668.145 | 643.019 | 98.6839 | 7346.53 | 2606.78 | 177.297 | 16.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.00126 | 1.92448 |
| cpu_ms | 2.04659 | 1.91821 |
| minstructions | 1.04384 | 1.04782 |
| peak_rss_mib | 7.59946 | 7.60013 |
| work_rss_mib | 1.8021 | 1.82662 |
