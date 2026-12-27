---
schema: sanguine-bench/v1
case: sparse_LinearSVC
module: svm
features: svm.LinearSVC
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.29e-09
max_rel_error: 1.29e-09
heap_allocs_per_run: 54763
heap_bytes_per_run: 1143851384
---

# sparse_LinearSVC

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 1262 | 1219.25 | 1324.83 | 5691.25 | 449.177 | 38533.1 | 10289.9 | 369.703 | 325.328 |
| sklearn | 5 | 2428.17 | 2358.49 | 2511.06 | 2394.99 | 98.1188 | 28151.2 | 9398.33 | 200.266 | 17.75 |
| sklearn_1t | 5 | 2559.34 | 2523.28 | 2974.4 | 2535.61 | 95.6588 | 28155.6 | 9476.12 | 200.406 | 17.8281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.92406 | 2.028 |
| cpu_ms | 0.420819 | 0.445528 |
| minstructions | 0.730573 | 0.730687 |
| peak_rss_mib | 0.541693 | 0.542073 |
| work_rss_mib | 0.0545603 | 0.0548004 |
