---
schema: sanguine-bench/v1
case: empirical_covariance
module: covariance
features: covariance.empirical_covariance
workload: 20000 rows, 60 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 5.95e-14
max_rel_error: 1.19e-14
heap_allocs_per_run: 25
heap_bytes_per_run: 126304
---

# empirical_covariance

20000 rows, 60 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 516 | 0.588562 | 0.500709 | 0.629416 | 0.853267 | 146.537 | 14.0388 | 2.79052 | 16.7656 | 1.40625 |
| sklearn | 270 | 1.10598 | 1.0765 | 1.15708 | 1.00713 | 90.593 | 15.8261 | 3.68576 | 168.359 | 9.15625 |
| sklearn_1t | 270 | 1.10775 | 1.07708 | 1.15621 | 0.859299 | 77.2378 | 16.0265 | 3.74341 | 168.188 | 8.98438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.87912 | 1.88213 |
| cpu_ms | 1.18032 | 1.00707 |
| minstructions | 1.12731 | 1.14159 |
| peak_rss_mib | 10.0419 | 10.0317 |
| work_rss_mib | 6.51111 | 6.38889 |
