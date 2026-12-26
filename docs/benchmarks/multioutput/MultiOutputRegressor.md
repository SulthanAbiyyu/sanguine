---
schema: sanguine-bench/v1
case: MultiOutputRegressor
module: multioutput
features: multioutput.MultiOutputRegressor
workload: 20000 rows, 20 columns, 8 targets, Ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.69e-14
max_rel_error: 4.69e-14
heap_allocs_per_run: 259
heap_bytes_per_run: 10130008
---

# MultiOutputRegressor

20000 rows, 20 columns, 8 targets, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 83 | 3.55846 | 3.47071 | 4.13004 | 3.5852 | 98.7658 | 74.9951 | 12.6304 | 14.0469 | 3.20312 |
| sklearn | 42 | 7.25894 | 7.11025 | 7.52992 | 5.74414 | 78.8167 | 132.504 | 24.6208 | 160.766 | 2.85938 |
| sklearn_1t | 41 | 7.27304 | 7.16117 | 7.91917 | 5.45338 | 74.0082 | 129.193 | 23.9275 | 161.031 | 3.09375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.03991 | 2.04387 |
| cpu_ms | 1.60218 | 1.52108 |
| minstructions | 1.76684 | 1.72269 |
| peak_rss_mib | 11.4449 | 11.4638 |
| work_rss_mib | 0.892683 | 0.965854 |
