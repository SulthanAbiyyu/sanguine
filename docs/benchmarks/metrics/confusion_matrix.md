---
schema: sanguine-bench/v1
case: confusion_matrix
module: metrics
features: metrics.confusion_matrix
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8
heap_bytes_per_run: 5328
---

# confusion_matrix

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1264 | 0.23675 | 0.2365 | 0.239666 | 0.237301 | 99.9197 | 6.32442 | 0.958967 | 6.3125 | 0.1875 |
| sklearn | 290 | 1.02819 | 1.01763 | 1.09421 | 0.847842 | 81.9789 | 22.6736 | 3.71674 | 135.031 | 0.125 |
| sklearn_1t | 290 | 1.02681 | 1.01879 | 1.09479 | 0.876533 | 84.7485 | 22.5028 | 3.82732 | 134.891 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.34293 | 4.33712 |
| cpu_ms | 3.57285 | 3.69376 |
| minstructions | 3.58508 | 3.55808 |
| peak_rss_mib | 21.3911 | 21.3688 |
| work_rss_mib | 0.666667 | 0 |
