---
schema: sanguine-bench/v1
case: sparse_ExtraTreeClassifier
module: tree
features: tree.ExtraTreeClassifier
workload: 20000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 202
heap_bytes_per_run: 41735580
---

# sparse_ExtraTreeClassifier

20000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 56 | 5.47971 | 5.05596 | 5.72492 | 8.14518 | 149.318 | 117.129 | 29.743 | 65.125 | 26.8438 |
| sklearn | 17 | 17.782 | 14.5603 | 22.4927 | 65.1919 | 359.519 | 95.624 | 79.4925 | 175.953 | 2.59375 |
| sklearn_1t | 14 | 22.8533 | 18.643 | 26.8987 | 133.251 | 587.882 | 93.2295 | 131.787 | 175.703 | 2.29688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.24507 | 4.17053 |
| cpu_ms | 8.00375 | 16.3595 |
| minstructions | 0.816399 | 0.795956 |
| peak_rss_mib | 2.70178 | 2.69794 |
| work_rss_mib | 0.096624 | 0.0855646 |
