---
schema: sanguine-bench/v1
case: pair_confusion_matrix
module: metrics
features: metrics.cluster.pair_confusion_matrix
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 58
heap_bytes_per_run: 1218296
---

# pair_confusion_matrix

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 500 | 0.591958 | 0.585167 | 0.650167 | 0.599517 | 99.7483 | 10.2992 | 2.39795 | 6.65625 | 0.5 |
| sklearn | 52 | 5.85471 | 5.53479 | 6.01221 | 4.52926 | 78.2822 | 64.1361 | 19.7245 | 137.875 | 4.10938 |
| sklearn_1t | 50 | 5.97985 | 5.74787 | 6.46217 | 4.70884 | 78.4312 | 64.4915 | 20.354 | 138.844 | 5.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.89041 | 10.1018 |
| cpu_ms | 7.55486 | 7.8544 |
| minstructions | 6.22728 | 6.26179 |
| peak_rss_mib | 20.7136 | 20.8592 |
| work_rss_mib | 8.21875 | 10.25 |
