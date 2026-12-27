---
schema: sanguine-bench/v1
case: sparse_SVR
module: svm
features: svm.SVR
workload: 1000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.01
max_abs_error: 2.44e-07
max_rel_error: 1.67e-07
heap_allocs_per_run: 2259
heap_bytes_per_run: 57030304
---

# sparse_SVR

1000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 43 | 6.95188 | 6.79796 | 7.906 | 15.0084 | 212.377 | 218.968 | 52.6672 | 21.2656 | 12.9844 |
| sklearn | 5 | 329.282 | 328.777 | 329.993 | 317.938 | 96.5559 | 2406.44 | 1298.5 | 143.234 | 5.40625 |
| sklearn_1t | 5 | 331.213 | 329.17 | 333.92 | 319.185 | 96.2813 | 2400.69 | 1302.26 | 143.375 | 5.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 47.3659 | 47.6437 |
| cpu_ms | 21.184 | 21.2672 |
| minstructions | 10.9899 | 10.9637 |
| peak_rss_mib | 6.73549 | 6.7421 |
| work_rss_mib | 0.416366 | 0.406739 |
