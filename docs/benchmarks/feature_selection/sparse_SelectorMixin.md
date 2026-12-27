---
schema: sanguine-bench/v1
case: sparse_SelectorMixin
module: feature_selection
features: feature_selection.SelectorMixin
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 40
heap_bytes_per_run: 54517136
---

# sparse_SelectorMixin

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 135 | 2.18312 | 2.13971 | 2.45617 | 2.22621 | 99.5947 | 51.4252 | 8.80623 | 114.391 | 0.203125 |
| sklearn | 38 | 8.02056 | 7.93417 | 8.44696 | 6.22954 | 77.3825 | 77.3475 | 27.3159 | 257.188 | 6.4375 |
| sklearn_1t | 38 | 8.02269 | 7.89442 | 8.10879 | 6.51097 | 81.1727 | 81.0768 | 28.1288 | 257.125 | 6.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.67389 | 3.67486 |
| cpu_ms | 2.79827 | 2.92469 |
| minstructions | 1.50408 | 1.5766 |
| peak_rss_mib | 2.24833 | 2.24778 |
| work_rss_mib | 31.6923 | 30.7692 |
