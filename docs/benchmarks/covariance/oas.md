---
schema: sanguine-bench/v1
case: oas
module: covariance
features: covariance.oas
workload: 20000 rows, 60 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 6.04e-14
max_rel_error: 1.22e-14
heap_allocs_per_run: 38
heap_bytes_per_run: 249536
---

# oas

20000 rows, 60 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 515 | 0.593667 | 0.509083 | 0.6275 | 0.874694 | 150.119 | 14.1366 | 2.87857 | 16.7969 | 1.4375 |
| sklearn | 195 | 1.53 | 1.47729 | 1.606 | 1.43497 | 93.2962 | 24.9716 | 5.19304 | 168.594 | 9.5 |
| sklearn_1t | 193 | 1.54954 | 1.49921 | 1.61179 | 1.23278 | 79.2097 | 24.8778 | 5.28244 | 168.375 | 9.29688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.5772 | 2.61012 |
| cpu_ms | 1.64054 | 1.40938 |
| minstructions | 1.76645 | 1.75982 |
| peak_rss_mib | 10.0372 | 10.0242 |
| work_rss_mib | 6.6087 | 6.46739 |
