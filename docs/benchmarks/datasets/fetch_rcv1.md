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
| sanguine | 5 | 770.428 | 763.214 | 814.946 | 3088.87 | 397.201 | 42083.2 | 11873.3 | 1756.94 | 1750.5 |
| sklearn | 5 | 1392.44 | 1387.76 | 1409.25 | 1376.12 | 98.5881 | 12646.5 | 5584.88 | 862.234 | 0.5 |
| sklearn_1t | 5 | 1386.49 | 1382.14 | 1400.12 | 1370.67 | 98.6708 | 12629.1 | 5584.67 | 861.906 | 0.296875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.80736 | 1.79963 |
| cpu_ms | 0.44551 | 0.443744 |
| minstructions | 0.300511 | 0.300099 |
| peak_rss_mib | 0.49076 | 0.490573 |
| work_rss_mib | 0.000285633 | 0.000169594 |
