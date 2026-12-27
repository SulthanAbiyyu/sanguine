---
schema: sanguine-bench/v1
case: sparse_ComplementNB
module: naive_bayes
features: naive_bayes.ComplementNB
workload: 20000 rows, 5000 columns, 50 values a row, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.13e-13
max_rel_error: 1.13e-13
heap_allocs_per_run: 20134
heap_bytes_per_run: 4996044
---

# sparse_ComplementNB

20000 rows, 5000 columns, 50 values a row, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 51 | 5.86992 | 5.74321 | 6.79838 | 5.95515 | 99.9204 | 121.431 | 23.5879 | 46.9219 | 2.59375 |
| sklearn | 39 | 7.68367 | 7.54854 | 7.86362 | 6.76983 | 87.9995 | 136.63 | 28.6883 | 187.047 | 5.0625 |
| sklearn_1t | 39 | 7.66954 | 7.51321 | 8.16796 | 7.11645 | 91.9715 | 140.801 | 29.5755 | 187.172 | 5.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.30899 | 1.30658 |
| cpu_ms | 1.1368 | 1.19501 |
| minstructions | 1.12516 | 1.15951 |
| peak_rss_mib | 3.98635 | 3.98901 |
| work_rss_mib | 1.95181 | 1.98795 |
