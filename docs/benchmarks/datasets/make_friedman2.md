---
schema: sanguine-bench/v1
case: make_friedman2
module: datasets
features: datasets.make_friedman2
workload: 1000000 rows, noise
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.42e-14
max_rel_error: 1.52e-16
heap_allocs_per_run: 250
heap_bytes_per_run: 56007568
---

# make_friedman2

1000000 rows, noise

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 22 | 13.9121 | 13.7735 | 14.0614 | 14.076 | 101.008 | 370.042 | 56.7173 | 59.8438 | 53.7188 |
| sklearn | 12 | 24.9 | 24.7504 | 25.6712 | 19.3928 | 77.4553 | 501.387 | 85.8807 | 212.438 | 67.5625 |
| sklearn_1t | 13 | 24.748 | 24.633 | 25.3922 | 20.2294 | 81.5219 | 506.708 | 89.297 | 212.453 | 67.4062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.78981 | 1.77888 |
| cpu_ms | 1.37772 | 1.43715 |
| minstructions | 1.35495 | 1.36932 |
| peak_rss_mib | 3.54987 | 3.55013 |
| work_rss_mib | 1.25771 | 1.2548 |
