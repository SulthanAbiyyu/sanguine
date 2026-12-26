---
schema: sanguine-bench/v1
case: LogisticRegression
module: linear_model
features: linear_model.LogisticRegression
workload: 20000 rows, 20 columns, 2 classes, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.32e-07
max_rel_error: 8.7e-08
heap_allocs_per_run: 598
heap_bytes_per_run: 3269464
---

# LogisticRegression

20000 rows, 20 columns, 2 classes, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 110 | 2.73096 | 2.6955 | 2.76492 | 2.72075 | 99.5749 | 67.5978 | 10.6668 | 10.8281 | 1.0625 |
| sklearn | 47 | 6.46387 | 6.27508 | 6.92921 | 6.87092 | 105.519 | 88.3124 | 26.1848 | 145.25 | 1.5625 |
| sklearn_1t | 47 | 6.46158 | 6.25283 | 6.85463 | 5.32177 | 81.8909 | 88.5588 | 22.3459 | 144.094 | 0.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.36689 | 2.36605 |
| cpu_ms | 2.52538 | 1.956 |
| minstructions | 1.30644 | 1.31008 |
| peak_rss_mib | 13.4141 | 13.3074 |
| work_rss_mib | 1.47059 | 0.529412 |
