---
schema: sanguine-bench/v1
case: check_array
module: utils
features: utils.check_array
workload: 100000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8
heap_bytes_per_run: 2237
---

# check_array

100000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 938 | 0.319917 | 0.286542 | 0.336041 | 1.98983 | 622.239 | 25.3995 | 6.85173 | 45.25 | 0.734375 |
| sklearn | 453 | 0.633 | 0.609583 | 0.755167 | 0.519861 | 78.4738 | 20.6241 | 2.14472 | 187.156 | 0.015625 |
| sklearn_1t | 479 | 0.625208 | 0.612417 | 0.643875 | 0.487498 | 77.7696 | 20.6165 | 2.1612 | 187.203 | 0.046875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.97864 | 1.95428 |
| cpu_ms | 0.261258 | 0.244994 |
| minstructions | 0.811987 | 0.811689 |
| peak_rss_mib | 4.13605 | 4.13709 |
| work_rss_mib | 0.0212766 | 0.0638298 |
