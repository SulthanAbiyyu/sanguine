---
schema: sanguine-bench/v1
case: sparse_LinearSVR
module: svm
features: svm.LinearSVR
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 6.38e-16
max_rel_error: 6.38e-16
heap_allocs_per_run: 40124
heap_bytes_per_run: 57606376
---

# sparse_LinearSVR

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 62.7531 | 61.5435 | 63.7073 | 63.1543 | 100.977 | 1050.91 | 254.909 | 61.4219 | 17.0781 |
| sklearn | 5 | 69.7173 | 68.7774 | 69.8037 | 64.0255 | 92.1709 | 730.745 | 266.543 | 200.188 | 16.4688 |
| sklearn_1t | 5 | 67.1812 | 66.4347 | 68.5112 | 61.4102 | 91.1412 | 728.997 | 254.772 | 200.219 | 16.2812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.11098 | 1.07056 |
| cpu_ms | 1.01379 | 0.972382 |
| minstructions | 0.695343 | 0.69368 |
| peak_rss_mib | 3.25922 | 3.25973 |
| work_rss_mib | 0.964318 | 0.953339 |
