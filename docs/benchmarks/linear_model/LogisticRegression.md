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
max_abs_error: 1.32e-07
max_rel_error: 8.7e-08
heap_allocs_per_run: 643
heap_bytes_per_run: 3283232
---

# LogisticRegression

20000 rows, 20 columns, 2 classes, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 105 | 2.87438 | 2.85162 | 2.90833 | 2.88314 | 100.25 | 77.8866 | 11.2905 | 11.2656 | 1.25 |
| sklearn | 47 | 6.37754 | 6.19604 | 6.86763 | 5.04202 | 78.313 | 86.4005 | 21.5659 | 157.859 | 0.515625 |
| sklearn_1t | 47 | 6.42213 | 6.20312 | 6.76521 | 5.60429 | 86.7049 | 88.6364 | 23.1502 | 157.906 | 0.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.21876 | 2.23427 |
| cpu_ms | 1.74879 | 1.94381 |
| minstructions | 1.10931 | 1.13802 |
| peak_rss_mib | 14.0125 | 14.0166 |
| work_rss_mib | 0.4125 | 0.55 |
