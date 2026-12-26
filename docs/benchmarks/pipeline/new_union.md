---
schema: sanguine-bench/v1
case: new_union
module: pipeline
features: pipeline.make_union
workload: 50000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 9.99e-15
max_rel_error: 5.68e-15
heap_allocs_per_run: 25
heap_bytes_per_run: 16002024
---

# new_union

50000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 212 | 1.41498 | 1.40525 | 1.42825 | 1.4182 | 100.022 | 48.1513 | 5.74026 | 33.0625 | 23.1406 |
| sklearn | 72 | 4.21069 | 4.0535 | 4.33554 | 3.48407 | 82.5135 | 97.313 | 15.1474 | 166.703 | 22.5312 |
| sklearn_1t | 72 | 4.15656 | 4.05713 | 4.29275 | 3.40051 | 81.5453 | 97.3129 | 14.8426 | 167.281 | 23.1562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.9758 | 2.93754 |
| cpu_ms | 2.45668 | 2.39776 |
| minstructions | 2.02098 | 2.02098 |
| peak_rss_mib | 5.04206 | 5.05955 |
| work_rss_mib | 0.973666 | 1.00068 |
