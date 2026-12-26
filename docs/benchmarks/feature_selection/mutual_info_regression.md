---
schema: sanguine-bench/v1
case: mutual_info_regression
module: feature_selection
features: feature_selection.mutual_info_regression
workload: 3000 rows, 8 columns, a number as the target
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 4e-14
max_rel_error: 2.13e-14
heap_allocs_per_run: 167
heap_bytes_per_run: 1675616
---

# mutual_info_regression

3000 rows, 8 columns, a number as the target

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 80 | 3.79237 | 3.72737 | 3.85096 | 22.699 | 598.048 | 183.263 | 78.7956 | 12.0469 | 5.34375 |
| sklearn | 8 | 38.2921 | 37.6776 | 38.7976 | 31.3932 | 82.045 | 560.664 | 135.527 | 150.656 | 0 |
| sklearn_1t | 8 | 37.7777 | 37.6528 | 38.2057 | 29.2447 | 77.3304 | 563.175 | 131.319 | 150.5 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.0971 | 9.96149 |
| cpu_ms | 1.38302 | 1.28837 |
| minstructions | 3.05934 | 3.07305 |
| peak_rss_mib | 12.5058 | 12.4929 |
| work_rss_mib | 0 | 0 |
