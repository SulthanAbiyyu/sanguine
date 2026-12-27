---
schema: sanguine-bench/v1
case: sparse_LabelSpreading
module: semi_supervised
features: semi_supervised.LabelSpreading
workload: 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 661
heap_bytes_per_run: 93883992
---

# sparse_LabelSpreading

2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 20 | 14.2285 | 12.207 | 25.371 | 63.1233 | 418.095 | 734.702 | 195.985 | 50.4531 | 40.7812 |
| sklearn | 7 | 45.0842 | 43.1798 | 47.1002 | 24.8901 | 55.3651 | 737.141 | 124.336 | 232.547 | 91.7344 |
| sklearn_1t | 8 | 42.099 | 41.687 | 42.5008 | 21.8002 | 51.82 | 734.325 | 127.152 | 232.438 | 91.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.16858 | 2.95877 |
| cpu_ms | 0.394309 | 0.345359 |
| minstructions | 1.00332 | 0.999487 |
| peak_rss_mib | 4.60917 | 4.607 |
| work_rss_mib | 2.24943 | 2.25287 |
