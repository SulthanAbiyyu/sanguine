---
schema: sanguine-bench/v1
case: mean_absolute_error
module: metrics
features: metrics.mean_absolute_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.16e-17
max_rel_error: 4.16e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_absolute_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.017459 | 0.017375 | 0.017583 | 0.0176063 | 100.35 | 0.675751 | 0.0709741 | 4.375 | 0.09375 |
| sklearn | 1925 | 0.155208 | 0.1475 | 0.161208 | 0.133535 | 85.8017 | 2.86324 | 0.573458 | 135.094 | 0.171875 |
| sklearn_1t | 1922 | 0.155188 | 0.14875 | 0.162042 | 0.129839 | 83.2966 | 2.81582 | 0.559258 | 135.078 | 0.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.88986 | 8.88868 |
| cpu_ms | 7.58447 | 7.37458 |
| minstructions | 4.23712 | 4.16695 |
| peak_rss_mib | 30.8786 | 30.875 |
| work_rss_mib | 1.83333 | 0.666667 |
