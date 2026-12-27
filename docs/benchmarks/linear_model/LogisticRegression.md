---
schema: sanguine-bench/v1
case: LogisticRegression
module: linear_model
features: linear_model.LogisticRegression
workload: 20000 rows, 20 columns, 2 classes, tolerance 1e-8
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 4.26e-07
max_rel_error: 1.1e-07
heap_allocs_per_run: 650
heap_bytes_per_run: 11134240
---

# LogisticRegression

20000 rows, 20 columns, 2 classes, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 125 | 2.371 | 2.34358 | 2.66142 | 2.40898 | 100.096 | 60.5359 | 9.19758 | 14.9531 | 4.89062 |
| sklearn | 47 | 6.38975 | 6.28167 | 6.71767 | 6.42967 | 99.8542 | 91.2695 | 25.6852 | 139.484 | 0.875 |
| sklearn_1t | 47 | 6.43421 | 6.28488 | 6.71988 | 5.82919 | 90.2565 | 88.8083 | 23.8885 | 139.297 | 0.515625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.69496 | 2.71371 |
| cpu_ms | 2.66905 | 2.41978 |
| minstructions | 1.50769 | 1.46704 |
| peak_rss_mib | 9.32811 | 9.31557 |
| work_rss_mib | 0.178914 | 0.105431 |
