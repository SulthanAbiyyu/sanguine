---
schema: sanguine-bench/v1
case: isotonic_regression
module: isotonic
features: isotonic.isotonic_regression
workload: 100000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-15
max_rel_error: 7.44e-16
heap_allocs_per_run: 3
heap_bytes_per_run: 2400024
---

# isotonic_regression

100000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 519 | 0.56975 | 0.523875 | 0.642917 | 0.576127 | 99.5654 | 3.489 | 2.33101 | 9.5625 | 1 |
| sklearn | 477 | 0.61475 | 0.550541 | 0.719375 | 0.552697 | 87.7844 | 4.16229 | 2.3215 | 139.562 | 0.515625 |
| sklearn_1t | 495 | 0.594166 | 0.550375 | 0.700292 | 0.49379 | 81.3662 | 4.14605 | 2.13766 | 139.562 | 0.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.07898 | 1.04285 |
| cpu_ms | 0.959331 | 0.857086 |
| minstructions | 1.19298 | 1.18832 |
| peak_rss_mib | 14.5948 | 14.5948 |
| work_rss_mib | 0.515625 | 0.5 |
