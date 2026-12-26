---
schema: sanguine-bench/v1
case: fetch_rcv1
module: datasets
features: datasets.fetch_rcv1
workload: 804414 stories, 47236 words, 103 topics, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-14
max_abs_error: 8.15e-10
max_rel_error: 1.77e-15
heap_allocs_per_run: 236
heap_bytes_per_run: 1149319112
---

# fetch_rcv1

804414 stories, 47236 words, 103 topics, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 774.812 | 769.096 | 803.882 | 3113.01 | 398.442 | 42129 | 11878.5 | 1764.42 | 1757.97 |
| sklearn | 5 | 1389.92 | 1387.52 | 1409.54 | 1374.73 | 98.6587 | 12660.9 | 5572.52 | 862.219 | 0.5 |
| sklearn_1t | 5 | 1385.36 | 1382.22 | 1404.86 | 1369.19 | 98.5713 | 12635.8 | 5562.8 | 862.109 | 0.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.79388 | 1.78799 |
| cpu_ms | 0.441609 | 0.439828 |
| minstructions | 0.300528 | 0.299931 |
| peak_rss_mib | 0.488669 | 0.488607 |
| work_rss_mib | 0.000284419 | 0.000195538 |
