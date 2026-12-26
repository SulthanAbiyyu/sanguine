---
schema: sanguine-bench/v1
case: shuffle
module: utils
features: utils.shuffle
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 17
heap_bytes_per_run: 2129984
---

# shuffle

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2070 | 0.143209 | 0.139625 | 0.154625 | 0.144717 | 99.8931 | 3.58215 | 0.584052 | 11.4375 | 3.79688 |
| sklearn | 1002 | 0.294917 | 0.278875 | 0.323834 | 0.249433 | 83.351 | 6.41666 | 1.07498 | 138.5 | 3.92188 |
| sklearn_1t | 1012 | 0.29475 | 0.283875 | 0.308833 | 0.242882 | 81.9599 | 6.37199 | 1.05087 | 136.453 | 1.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.05934 | 2.05818 |
| cpu_ms | 1.72359 | 1.67833 |
| minstructions | 1.79129 | 1.77882 |
| peak_rss_mib | 12.1093 | 11.9303 |
| work_rss_mib | 1.03292 | 0.502058 |
