---
schema: sanguine-bench/v1
case: power_transform
module: preprocessing
features: preprocessing.power_transform
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 5.3e-08
max_rel_error: 1.77e-08
heap_allocs_per_run: 35
heap_bytes_per_run: 8001264
---

# power_transform

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 19 | 15.9799 | 15.9344 | 16.0776 | 15.9238 | 99.6283 | 415.709 | 64.4191 | 12.7656 | 2.45312 |
| sklearn | 5 | 284.54 | 282.716 | 287.919 | 274.704 | 96.3461 | 5074.6 | 1124.66 | 140.984 | 3.92188 |
| sklearn_1t | 5 | 286.876 | 283.063 | 309.879 | 278.876 | 95.9367 | 5057.63 | 1132.65 | 141.938 | 5.01562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.8061 | 17.9523 |
| cpu_ms | 17.2511 | 17.5131 |
| minstructions | 12.2071 | 12.1663 |
| peak_rss_mib | 11.0441 | 11.1187 |
| work_rss_mib | 1.59873 | 2.04459 |
