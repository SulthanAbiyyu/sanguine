---
schema: sanguine-bench/v1
case: TransformedTargetRegressor
module: compose
features: compose.TransformedTargetRegressor
workload: 20000 rows, 20 columns, ridge on cube roots
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.71e-12
max_rel_error: 1.17e-13
heap_allocs_per_run: 56
heap_bytes_per_run: 1826736
---

# TransformedTargetRegressor

20000 rows, 20 columns, ridge on cube roots

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 462 | 0.648896 | 0.643042 | 0.657083 | 0.647955 | 99.716 | 17.7211 | 2.36452 | 10.5156 | 0.96875 |
| sklearn | 239 | 1.16558 | 1.13375 | 1.64008 | 0.969358 | 77.1658 | 21.406 | 4.15625 | 145.672 | 3.26562 |
| sklearn_1t | 261 | 1.146 | 1.13013 | 1.17779 | 0.900565 | 78.2921 | 21.4285 | 4.01334 | 145.422 | 2.82812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.79626 | 1.76608 |
| cpu_ms | 1.49603 | 1.38986 |
| minstructions | 1.20794 | 1.20921 |
| peak_rss_mib | 13.8529 | 13.8291 |
| work_rss_mib | 3.37097 | 2.91935 |
