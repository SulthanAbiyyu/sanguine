---
schema: sanguine-bench/v1
case: normalized_mutual_info_score
module: metrics
features: metrics.normalized_mutual_info_score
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

# normalized_mutual_info_score

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 490 | 0.588041 | 0.585625 | 0.705542 | 0.607982 | 99.1773 | 10.3073 | 2.40222 | 7.45312 | 1.28125 |
| sklearn | 42 | 7.12465 | 6.9715 | 7.75396 | 6.25493 | 86.3153 | 96.8703 | 27.2198 | 138.234 | 4.21875 |
| sklearn_1t | 40 | 7.29844 | 7.11104 | 10.273 | 5.95902 | 78.0996 | 95.0957 | 25.9306 | 138.984 | 4.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 12.1159 | 12.4114 |
| cpu_ms | 10.288 | 9.80132 |
| minstructions | 9.39826 | 9.22609 |
| peak_rss_mib | 18.5472 | 18.6478 |
| work_rss_mib | 3.29268 | 3.60976 |
