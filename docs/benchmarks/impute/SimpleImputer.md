---
schema: sanguine-bench/v1
case: SimpleImputer
module: impute
features: impute.SimpleImputer
workload: 100000 rows, 20 columns, a tenth missing
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.44e-16
max_rel_error: 4.44e-16
heap_allocs_per_run: 32
heap_bytes_per_run: 16005576
---

# SimpleImputer

100000 rows, 20 columns, a tenth missing

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 119 | 2.56383 | 2.21683 | 2.85033 | 4.98842 | 196.348 | 85.5472 | 15.3367 | 53.7656 | 16.0312 |
| sklearn | 20 | 14.8678 | 14.0942 | 16.8612 | 16.2971 | 108.19 | 194.763 | 58.2681 | 223.875 | 41.2969 |
| sklearn_1t | 23 | 13.7895 | 12.7863 | 13.9464 | 21.1339 | 156.343 | 196.083 | 71.7517 | 219.375 | 36.8594 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.79906 | 5.37849 |
| cpu_ms | 3.267 | 4.2366 |
| minstructions | 2.27668 | 2.29211 |
| peak_rss_mib | 4.16391 | 4.08021 |
| work_rss_mib | 2.57602 | 2.29922 |
