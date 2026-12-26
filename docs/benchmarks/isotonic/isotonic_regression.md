---
schema: sanguine-bench/v1
case: isotonic_regression
module: isotonic
features: isotonic.isotonic_regression
workload: 100000 rows
date: 2026-12-27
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
| sanguine | 741 | 0.372584 | 0.335417 | 0.627792 | 0.406008 | 100.243 | 3.98578 | 1.63712 | 9.8125 | 1.01562 |
| sklearn | 485 | 0.603667 | 0.561458 | 0.710291 | 0.49908 | 80.6629 | 4.45599 | 2.20329 | 155.984 | 0 |
| sklearn_1t | 436 | 0.656729 | 0.594833 | 0.874291 | 0.551808 | 80.2384 | 4.16388 | 2.29648 | 156.109 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.62022 | 1.76263 |
| cpu_ms | 1.22924 | 1.35911 |
| minstructions | 1.11797 | 1.04468 |
| peak_rss_mib | 15.8965 | 15.9092 |
| work_rss_mib | 0 | 0 |
