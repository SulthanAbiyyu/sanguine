---
schema: sanguine-bench/v1
case: classification_report
module: metrics
features: metrics.classification_report
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 86
heap_bytes_per_run: 30400
---

# classification_report

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1109 | 0.269125 | 0.268708 | 0.276209 | 0.269606 | 99.649 | 7.63328 | 1.08958 | 6.64062 | 0.203125 |
| sklearn | 44 | 6.71117 | 6.66867 | 7.23062 | 6.3494 | 92.9293 | 136.018 | 26.2652 | 135.859 | 1.64062 |
| sklearn_1t | 45 | 6.76329 | 6.67329 | 7.08996 | 5.55924 | 81.6486 | 134.631 | 24.0977 | 135.828 | 1.64062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 24.937 | 25.1307 |
| cpu_ms | 23.5506 | 20.6198 |
| minstructions | 17.8191 | 17.6374 |
| peak_rss_mib | 20.4588 | 20.4541 |
| work_rss_mib | 8.07692 | 8.07692 |
