---
schema: sanguine-bench/v1
case: is_multilabel
module: utils
features: utils.multiclass.is_multilabel
workload: 100000 rows, 10 labels
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# is_multilabel

100000 rows, 10 labels

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1932 | 0.154792 | 0.154625 | 0.158625 | 0.1544 | 99.3953 | 3.3735 | 0.625424 | 36.625 | 0.109375 |
| sklearn | 123 | 2.43892 | 2.39483 | 2.48142 | 1.8468 | 75.6199 | 42.3166 | 8.14342 | 165.109 | 0.78125 |
| sklearn_1t | 124 | 2.42771 | 2.39083 | 2.46813 | 1.97916 | 81.4534 | 43.008 | 8.49586 | 165.406 | 1.10938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.7561 | 15.6837 |
| cpu_ms | 11.9611 | 12.8184 |
| minstructions | 12.5438 | 12.7488 |
| peak_rss_mib | 4.50811 | 4.51621 |
| work_rss_mib | 7.14286 | 10.1429 |
