---
schema: sanguine-bench/v1
case: OAS_estimator
module: covariance
features: covariance.OAS
workload: 20000 rows, 60 columns, with the precision
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.36e-14
max_rel_error: 4.36e-14
heap_allocs_per_run: 452
heap_bytes_per_run: 839552
---

# OAS_estimator

20000 rows, 60 columns, with the precision

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 395 | 0.733083 | 0.643541 | 1.01825 | 1.03801 | 136.641 | 16.7949 | 3.49108 | 17.8438 | 2.48438 |
| sklearn | 196 | 1.52873 | 1.49017 | 1.58292 | 1.29771 | 84.6352 | 25.5345 | 5.25375 | 168.484 | 9.39062 |
| sklearn_1t | 197 | 1.52117 | 1.4775 | 1.57404 | 1.20084 | 78.7034 | 24.9099 | 5.14703 | 168.391 | 9.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.08534 | 2.07503 |
| cpu_ms | 1.25018 | 1.15687 |
| minstructions | 1.52037 | 1.48318 |
| peak_rss_mib | 9.44221 | 9.43695 |
| work_rss_mib | 3.77987 | 3.77358 |
