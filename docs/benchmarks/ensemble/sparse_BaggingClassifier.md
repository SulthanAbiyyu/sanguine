---
schema: sanguine-bench/v1
case: sparse_BaggingClassifier
module: ensemble
features: ensemble.BaggingClassifier
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 56623
heap_bytes_per_run: 457834328
---

# sparse_BaggingClassifier

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 1362.39 | 1348.36 | 1385.6 | 3031.68 | 222.373 | 44077 | 10526 | 38.0781 | 23.7188 |
| sklearn | 5 | 4992.56 | 4971.21 | 5070.15 | 4987.68 | 99.6665 | 44954.6 | 20125.8 | 148.922 | 2.10938 |
| sklearn_1t | 5 | 4975.48 | 4968.25 | 5023.43 | 4964.52 | 99.5599 | 44947.2 | 20056.6 | 149.031 | 2.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.66455 | 3.65201 |
| cpu_ms | 1.64519 | 1.63755 |
| minstructions | 1.01991 | 1.01974 |
| peak_rss_mib | 3.91096 | 3.91383 |
| work_rss_mib | 0.0889328 | 0.0895916 |
