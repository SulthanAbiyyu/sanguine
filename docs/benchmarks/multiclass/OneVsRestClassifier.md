---
schema: sanguine-bench/v1
case: OneVsRestClassifier
module: multiclass
features: multiclass.OneVsRestClassifier
workload: 5000 rows, 20 columns, 6 classes, LogisticRegression
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3716
heap_bytes_per_run: 9787144
---

# OneVsRestClassifier

5000 rows, 20 columns, 6 classes, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 65 | 4.6205 | 4.58 | 4.65842 | 4.60723 | 99.7207 | 127.365 | 18.1387 | 9.0625 | 1.79688 |
| sklearn | 20 | 15.148 | 14.9992 | 16.0255 | 10.8576 | 71.1236 | 210.998 | 43.4186 | 151.422 | 0.390625 |
| sklearn_1t | 20 | 15.3765 | 15.0712 | 16.3562 | 12.1046 | 78.2586 | 214.068 | 47.1909 | 151.516 | 0.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.27843 | 3.32788 |
| cpu_ms | 2.35665 | 2.6273 |
| minstructions | 1.65663 | 1.68074 |
| peak_rss_mib | 16.7086 | 16.719 |
| work_rss_mib | 0.217391 | 0.208696 |
