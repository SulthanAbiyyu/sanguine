---
schema: sanguine-bench/v1
case: ScoringMonitorLog
module: callback
features: callback.ScoringMonitorLog
workload: A log of 10000 scores
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 40029
heap_bytes_per_run: 6994680
---

# ScoringMonitorLog

A log of 10000 scores

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 361 | 0.829875 | 0.81 | 0.8595 | 0.831058 | 99.7849 | 21.5239 | 3.35413 | 11.1406 | 4.84375 |
| sklearn | 96 | 1.27619 | 1.19046 | 10.8409 | 2.10328 | 66.8977 | 36.1027 | 9.55887 | 157.438 | 3.09375 |
| sklearn_1t | 96 | 1.27594 | 1.19704 | 10.852 | 2.16376 | 69.1891 | 36.1396 | 9.85 | 157.5 | 2.79688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.53781 | 1.53751 |
| cpu_ms | 2.53084 | 2.60362 |
| minstructions | 1.67733 | 1.67904 |
| peak_rss_mib | 14.1318 | 14.1374 |
| work_rss_mib | 0.63871 | 0.577419 |
