---
schema: sanguine-bench/v1
case: sparse_StandardScaler
module: preprocessing
features: preprocessing.StandardScaler
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 7.11e-15
max_rel_error: 4.04e-16
heap_allocs_per_run: 34
heap_bytes_per_run: 40942408
---

# sparse_StandardScaler

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 29 | 10.1643 | 9.94363 | 11.7616 | 10.3962 | 99.5317 | 251.388 | 41.2773 | 133.875 | 19.7344 |
| sklearn | 22 | 13.576 | 12.7035 | 15.4681 | 14.0892 | 102.941 | 213.042 | 54.2044 | 269.781 | 19.125 |
| sklearn_1t | 24 | 12.7419 | 12.5602 | 13.2325 | 11.7666 | 91.8282 | 210.002 | 49.2309 | 269.922 | 19.3594 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.33565 | 1.25359 |
| cpu_ms | 1.35522 | 1.13181 |
| minstructions | 0.847464 | 0.835368 |
| peak_rss_mib | 2.01517 | 2.01622 |
| work_rss_mib | 0.969121 | 0.980998 |
