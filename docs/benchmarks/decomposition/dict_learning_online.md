---
schema: sanguine-bench/v1
case: dict_learning_online
module: decomposition
features: decomposition.dict_learning_online
workload: 2000 rows, 30 columns, 10 words, up to 100 rounds
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 7.22e-15
max_rel_error: 7.22e-15
heap_allocs_per_run: 103732
heap_bytes_per_run: 34176232
---

# dict_learning_online

2000 rows, 30 columns, 10 words, up to 100 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 38 | 8.0205 | 7.76446 | 8.14379 | 29.9411 | 373.515 | 405.423 | 105.031 | 12.8438 | 5.25 |
| sklearn | 5 | 1384.81 | 1382.77 | 1411.94 | 1377.93 | 99.0896 | 23860 | 5568.79 | 150.438 | 0.40625 |
| sklearn_1t | 5 | 1376.44 | 1372.67 | 1399.44 | 1367.93 | 99.0891 | 23898.7 | 5528.36 | 150.266 | 0.234375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 172.659 | 171.615 |
| cpu_ms | 46.0213 | 45.6874 |
| minstructions | 58.852 | 58.9475 |
| peak_rss_mib | 11.7129 | 11.6995 |
| work_rss_mib | 0.077381 | 0.0446429 |
