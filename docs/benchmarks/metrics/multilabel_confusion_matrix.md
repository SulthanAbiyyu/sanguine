---
schema: sanguine-bench/v1
case: multilabel_confusion_matrix
module: metrics
features: metrics.multilabel_confusion_matrix
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 19
heap_bytes_per_run: 7240
---

# multilabel_confusion_matrix

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1396 | 0.213 | 0.212417 | 0.222916 | 0.214325 | 99.7261 | 5.9327 | 0.864269 | 6.32812 | 0.1875 |
| sklearn | 134 | 2.12887 | 2.04992 | 2.58367 | 1.82159 | 80.9262 | 43.9164 | 7.75728 | 138.406 | 3.26562 |
| sklearn_1t | 142 | 2.07465 | 2.04933 | 2.38854 | 2.38757 | 112.324 | 44.6956 | 9.45941 | 135.766 | 0.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.99472 | 9.74012 |
| cpu_ms | 8.49921 | 11.14 |
| minstructions | 7.40242 | 7.53377 |
| peak_rss_mib | 21.8716 | 21.4543 |
| work_rss_mib | 17.4167 | 2.66667 |
