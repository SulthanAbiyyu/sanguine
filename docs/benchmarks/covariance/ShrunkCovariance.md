---
schema: sanguine-bench/v1
case: ShrunkCovariance
module: covariance
features: covariance.ShrunkCovariance
workload: 20000 rows, 60 columns, with the precision
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4e-15
max_rel_error: 4e-15
heap_allocs_per_run: 452
heap_bytes_per_run: 811232
---

# ShrunkCovariance

20000 rows, 60 columns, with the precision

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 415 | 0.737042 | 0.630708 | 0.769541 | 1.00355 | 138.712 | 16.7106 | 3.32946 | 17.4219 | 2.01562 |
| sklearn | 155 | 1.92788 | 1.89175 | 2.01117 | 1.84053 | 94.9078 | 32.4773 | 6.5913 | 168.547 | 9.65625 |
| sklearn_1t | 154 | 1.94608 | 1.90242 | 2.03304 | 1.50017 | 76.6582 | 32.1387 | 6.47594 | 168.578 | 9.54688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.61569 | 2.6404 |
| cpu_ms | 1.83402 | 1.49486 |
| minstructions | 1.94352 | 1.92325 |
| peak_rss_mib | 9.67444 | 9.67623 |
| work_rss_mib | 4.7907 | 4.73643 |
