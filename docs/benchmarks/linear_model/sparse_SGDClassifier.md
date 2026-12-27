---
schema: sanguine-bench/v1
case: sparse_SGDClassifier
module: linear_model
features: linear_model.SGDClassifier
workload: 20000 rows, 5000 columns, 50 values a row, 5 classes, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.53e-14
max_rel_error: 2.22e-14
heap_allocs_per_run: 94
heap_bytes_per_run: 4911752
---

# sparse_SGDClassifier

20000 rows, 5000 columns, 50 values a row, 5 classes, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 52.4464 | 48.3487 | 53.562 | 203.485 | 394.931 | 1867.59 | 483.443 | 51.0469 | 6.6875 |
| sklearn | 5 | 94.6463 | 94.0461 | 94.995 | 73.418 | 77.6333 | 1170.08 | 337.43 | 183.984 | 2.04688 |
| sklearn_1t | 5 | 84.4667 | 80.7335 | 88.2137 | 17.704 | 21.1208 | 1204.39 | 331.536 | 184.078 | 2.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.80463 | 1.61054 |
| cpu_ms | 0.360803 | 0.0870039 |
| minstructions | 0.626518 | 0.644891 |
| peak_rss_mib | 3.60422 | 3.60606 |
| work_rss_mib | 0.306075 | 0.336449 |
