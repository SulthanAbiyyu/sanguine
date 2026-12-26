---
schema: sanguine-bench/v1
case: make_friedman3
module: datasets
features: datasets.make_friedman3
workload: 1000000 rows, noise
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 8.88e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 250
heap_bytes_per_run: 56007568
---

# make_friedman3

1000000 rows, noise

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.1167 | 20.0072 | 20.9815 | 20.3354 | 100.639 | 461.912 | 81.8955 | 59.875 | 53.75 |
| sklearn | 11 | 28.4471 | 28.2541 | 29.1333 | 23.4078 | 82.0125 | 574.147 | 101.431 | 204.844 | 60.1094 |
| sklearn_1t | 11 | 28.365 | 28.142 | 29.5583 | 24.3796 | 85.4388 | 577.675 | 104.069 | 205.141 | 60.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.4141 | 1.41002 |
| cpu_ms | 1.15109 | 1.19888 |
| minstructions | 1.24298 | 1.25062 |
| peak_rss_mib | 3.42119 | 3.42615 |
| work_rss_mib | 1.11831 | 1.12326 |
