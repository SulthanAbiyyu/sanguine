---
schema: sanguine-bench/v1
case: sparse_SimpleImputer
module: impute
features: impute.SimpleImputer
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4043
heap_bytes_per_run: 43656952
---

# sparse_SimpleImputer

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 32 | 9.378 | 8.99596 | 10.6 | 39.6466 | 413.983 | 416.165 | 135.188 | 53.4844 | 9.14062 |
| sklearn | 5 | 109.308 | 108.455 | 111.749 | 96.0892 | 87.4116 | 1915.41 | 405.79 | 192.266 | 9.73438 |
| sklearn_1t | 5 | 113.661 | 109.351 | 116.716 | 101.856 | 90.1373 | 1946.43 | 424.751 | 192.312 | 9.40625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.6557 | 12.12 |
| cpu_ms | 2.42364 | 2.56911 |
| minstructions | 4.60253 | 4.67707 |
| peak_rss_mib | 3.5948 | 3.59568 |
| work_rss_mib | 1.06496 | 1.02906 |
