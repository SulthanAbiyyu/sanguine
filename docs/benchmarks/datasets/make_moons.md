---
schema: sanguine-bench/v1
case: make_moons
module: datasets
features: datasets.make_moons
workload: 1000000 rows, noise
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 534
heap_bytes_per_run: 105564256
---

# make_moons

1000000 rows, noise

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 13 | 24.7592 | 24.5741 | 25.417 | 25.1804 | 101.112 | 438.521 | 101.339 | 93.5938 | 87.4688 |
| sklearn | 7 | 48.0607 | 46.1001 | 50.0574 | 48.83 | 101.217 | 657.453 | 197.607 | 231.859 | 87.1719 |
| sklearn_1t | 7 | 49.2809 | 47.0297 | 53.1892 | 65.9181 | 134.572 | 660.488 | 242.631 | 232.656 | 88.0781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.94113 | 1.99041 |
| cpu_ms | 1.93921 | 2.61784 |
| minstructions | 1.49925 | 1.50617 |
| peak_rss_mib | 2.4773 | 2.48581 |
| work_rss_mib | 0.996606 | 1.00697 |
