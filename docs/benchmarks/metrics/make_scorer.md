---
schema: sanguine-bench/v1
case: make_scorer
module: metrics
features: metrics.make_scorer
workload: F2 of 100000 predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 12
heap_bytes_per_run: 804576
---

# make_scorer

F2 of 100000 predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 934 | 0.263292 | 0.245875 | 0.567334 | 0.295666 | 92.043 | 6.10064 | 1.0853 | 9.67188 | 1.04688 |
| sklearn | 84 | 3.56935 | 3.46858 | 3.77617 | 2.96791 | 82.6885 | 48.9617 | 12.8225 | 156.688 | 3.375 |
| sklearn_1t | 84 | 3.56223 | 3.48537 | 3.726 | 2.04318 | 57.0507 | 46.777 | 10.2655 | 155.469 | 2.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.5567 | 13.5296 |
| cpu_ms | 10.038 | 6.91041 |
| minstructions | 8.02567 | 7.66757 |
| peak_rss_mib | 16.2003 | 16.0743 |
| work_rss_mib | 3.22388 | 1.9403 |
