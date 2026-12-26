---
schema: sanguine-bench/v1
case: check_x_y
module: utils
features: utils.check_X_y
workload: 100000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 10
heap_bytes_per_run: 2311
---

# check_x_y

100000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 882 | 0.34 | 0.308333 | 0.356333 | 2.09962 | 617.322 | 26.0693 | 7.1895 | 46.1406 | 0.765625 |
| sklearn | 452 | 0.656896 | 0.639209 | 0.702166 | 0.575634 | 86.6978 | 21.6348 | 2.46271 | 187.141 | 0 |
| sklearn_1t | 451 | 0.65775 | 0.640875 | 0.711041 | 0.591777 | 88.8912 | 21.4392 | 2.52649 | 188.094 | 0.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.93205 | 1.93456 |
| cpu_ms | 0.27416 | 0.281849 |
| minstructions | 0.829895 | 0.82239 |
| peak_rss_mib | 4.05588 | 4.07653 |
| work_rss_mib | 0 | 1.22449 |
