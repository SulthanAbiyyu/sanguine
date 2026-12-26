---
schema: sanguine-bench/v1
case: zero_one_loss
module: metrics
features: metrics.zero_one_loss
workload: 100000 labels in 10 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# zero_one_loss

100000 labels in 10 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2551 | 0.115708 | 0.106459 | 0.126042 | 0.116917 | 99.4139 | 2.07643 | 0.46608 | 6.21875 | 0.09375 |
| sklearn | 327 | 0.8995 | 0.89025 | 1.04508 | 0.698012 | 76.0305 | 21.0342 | 3.10716 | 135.172 | 0.25 |
| sklearn_1t | 321 | 0.902959 | 0.889375 | 1.04833 | 0.786702 | 83.907 | 20.801 | 3.39011 | 135.594 | 0.453125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.77388 | 7.80377 |
| cpu_ms | 5.97014 | 6.7287 |
| minstructions | 10.13 | 10.0177 |
| peak_rss_mib | 21.7362 | 21.804 |
| work_rss_mib | 2.66667 | 4.83333 |
