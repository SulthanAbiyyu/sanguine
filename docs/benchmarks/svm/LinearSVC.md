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
max_abs_error: 2.78e-15
max_rel_error: 2.78e-15
heap_allocs_per_run: 20535
heap_bytes_per_run: 114932424
---

# LinearSVC

20000 rows, 50 columns, three classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 25 | 12.2992 | 12.1368 | 12.5284 | 32.8199 | 266.43 | 278.62 | 129.184 | 119.828 | 105.391 |
| sklearn | 7 | 49.385 | 47.7688 | 51.8658 | 41.5475 | 83.827 | 618.078 | 179.309 | 177.438 | 16.2969 |
| sklearn_1t | 6 | 49.598 | 49.3172 | 51.3855 | 44.1103 | 88.1243 | 622.403 | 185.256 | 177.312 | 16.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.01531 | 4.03263 |
| cpu_ms | 1.26592 | 1.34401 |
| minstructions | 2.21835 | 2.23387 |
| peak_rss_mib | 1.48077 | 1.47972 |
| work_rss_mib | 0.154633 | 0.153002 |
