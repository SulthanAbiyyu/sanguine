---
schema: sanguine-bench/v1
case: contingency_matrix
module: metrics
features: metrics.cluster.contingency_matrix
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
heap_bytes_per_run: 1219040
---

# contingency_matrix

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 509 | 0.587709 | 0.567958 | 0.606208 | 0.589878 | 99.9246 | 10.294 | 2.38254 | 6.26562 | 0.109375 |
| sklearn | 79 | 3.83096 | 3.79217 | 3.93275 | 3.0469 | 79.3638 | 36.4712 | 13.497 | 137.781 | 3.92188 |
| sklearn_1t | 78 | 3.8745 | 3.80571 | 4.01962 | 3.13095 | 80.506 | 36.4607 | 13.8188 | 137.75 | 3.60938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.51846 | 6.59255 |
| cpu_ms | 5.1653 | 5.30779 |
| minstructions | 3.54295 | 3.54193 |
| peak_rss_mib | 21.99 | 21.985 |
| work_rss_mib | 35.8571 | 33 |
