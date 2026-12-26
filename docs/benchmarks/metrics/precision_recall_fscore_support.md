---
schema: sanguine-bench/v1
case: precision_recall_fscore_support
module: metrics
features: metrics.precision_recall_fscore_support
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 29
heap_bytes_per_run: 7968
---

# precision_recall_fscore_support

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1350 | 0.213292 | 0.212584 | 0.247917 | 0.220212 | 99.0902 | 5.94003 | 0.875197 | 6.3125 | 0.171875 |
| sklearn | 97 | 2.99646 | 2.89992 | 3.74987 | 2.34813 | 75.379 | 65.111 | 10.503 | 136.844 | 1.625 |
| sklearn_1t | 102 | 2.92506 | 2.89517 | 3.06804 | 2.05218 | 69.5282 | 63.3415 | 9.50991 | 135.125 | 0.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.0486 | 13.7139 |
| cpu_ms | 10.663 | 9.31911 |
| minstructions | 10.9614 | 10.6635 |
| peak_rss_mib | 21.6782 | 21.4059 |
| work_rss_mib | 9.45455 | 0.181818 |
