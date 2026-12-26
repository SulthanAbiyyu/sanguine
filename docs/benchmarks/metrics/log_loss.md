---
schema: sanguine-bench/v1
case: log_loss
module: metrics
features: metrics.log_loss
workload: 20000 samples, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 20
heap_bytes_per_run: 608692
---

# log_loss

20000 samples, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 3219 | 0.09275 | 0.091125 | 0.097958 | 0.0932649 | 100.082 | 2.52468 | 0.374498 | 3.4375 | 0.40625 |
| sklearn | 227 | 1.31458 | 1.28725 | 1.39746 | 1.16216 | 87.6157 | 29.8549 | 4.9519 | 135.5 | 0.515625 |
| sklearn_1t | 229 | 1.30638 | 1.27979 | 1.3595 | 1.10076 | 83.7968 | 29.3665 | 4.73593 | 135.594 | 0.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.1734 | 14.0849 |
| cpu_ms | 12.4609 | 11.8025 |
| minstructions | 11.8252 | 11.6317 |
| peak_rss_mib | 39.4182 | 39.4455 |
| work_rss_mib | 1.26923 | 1.23077 |
