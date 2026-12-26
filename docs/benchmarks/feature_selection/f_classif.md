---
schema: sanguine-bench/v1
case: f_classif
module: feature_selection
features: feature_selection.f_classif
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 9.63e-12
max_rel_error: 9.63e-12
heap_allocs_per_run: 27
heap_bytes_per_run: 100120
---

# f_classif

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 460 | 0.656021 | 0.60725 | 0.6655 | 1.37571 | 210.566 | 37.3616 | 4.53057 | 22.9688 | 1.07812 |
| sklearn | 75 | 4.02975 | 3.92125 | 4.17025 | 3.30834 | 81.7233 | 47.6195 | 13.3592 | 199.469 | 34.6875 |
| sklearn_1t | 73 | 4.08971 | 3.96921 | 4.53858 | 2.86964 | 69.049 | 46.4197 | 13.6309 | 199.609 | 34.7656 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.14272 | 6.23412 |
| cpu_ms | 2.40483 | 2.08593 |
| minstructions | 1.27456 | 1.24244 |
| peak_rss_mib | 8.68435 | 8.69048 |
| work_rss_mib | 32.1739 | 32.2464 |
