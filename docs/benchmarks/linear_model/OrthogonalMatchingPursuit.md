---
schema: sanguine-bench/v1
case: OrthogonalMatchingPursuit
module: linear_model
features: linear_model.OrthogonalMatchingPursuit
workload: 20000 rows, 100 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.73e-14
max_rel_error: 9.45e-15
heap_allocs_per_run: 181
heap_bytes_per_run: 932708
---

# OrthogonalMatchingPursuit

20000 rows, 100 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 150 | 1.98296 | 1.96196 | 2.09863 | 1.99837 | 99.7749 | 46.2761 | 7.58544 | 22.8281 | 1.03125 |
| sklearn | 106 | 2.82815 | 2.77821 | 2.95775 | 2.23924 | 78.6015 | 39.6545 | 9.616 | 170.875 | 16.3906 |
| sklearn_1t | 106 | 2.83615 | 2.78 | 2.96546 | 2.22626 | 78.095 | 39.0116 | 9.58537 | 170.781 | 16.1406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.42623 | 1.43026 |
| cpu_ms | 1.12053 | 1.11404 |
| minstructions | 0.856911 | 0.843018 |
| peak_rss_mib | 7.48528 | 7.48118 |
| work_rss_mib | 15.8939 | 15.6515 |
