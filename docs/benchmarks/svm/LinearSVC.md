---
schema: sanguine-bench/v1
case: LinearSVC
module: svm
features: svm.LinearSVC
workload: 20000 rows, 50 columns, three classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.78e-15
max_rel_error: 1.78e-15
heap_allocs_per_run: 20535
heap_bytes_per_run: 114932424
---

# LinearSVC

20000 rows, 50 columns, three classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.244 | 12.0526 | 12.9578 | 32.806 | 265.523 | 271.128 | 128.808 | 121.094 | 106.531 |
| sklearn | 7 | 48.9593 | 48.6789 | 50.7095 | 37.9589 | 76.8116 | 616.637 | 164.959 | 160.016 | 16.5312 |
| sklearn_1t | 6 | 49.6287 | 48.2595 | 76.007 | 39.4889 | 71.9802 | 620.116 | 172.269 | 160.5 | 16.8281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.99865 | 4.05333 |
| cpu_ms | 1.15707 | 1.20371 |
| minstructions | 2.27434 | 2.28717 |
| peak_rss_mib | 1.32142 | 1.32542 |
| work_rss_mib | 0.155177 | 0.157964 |
