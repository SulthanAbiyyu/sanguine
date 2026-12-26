---
schema: sanguine-bench/v1
case: SGDOneClassSVM
module: linear_model
features: linear_model.SGDOneClassSVM
workload: 20000 rows, 20 columns, 2 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.19e-18
max_rel_error: 2.19e-18
heap_allocs_per_run: 26
heap_bytes_per_run: 692072
---

# SGDOneClassSVM

20000 rows, 20 columns, 2 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 98 | 3.07725 | 3.04379 | 3.11275 | 3.07432 | 99.8705 | 46.4321 | 12.3992 | 9.84375 | 0.34375 |
| sklearn | 63 | 4.76404 | 4.70171 | 4.82487 | 3.69058 | 77.3315 | 70.8164 | 16.3156 | 143.656 | 0 |
| sklearn_1t | 63 | 4.77546 | 4.70237 | 4.8595 | 3.53497 | 73.9221 | 69.3128 | 15.7797 | 143.656 | 0.140625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.54815 | 1.55186 |
| cpu_ms | 1.20045 | 1.14984 |
| minstructions | 1.52516 | 1.49278 |
| peak_rss_mib | 14.5937 | 14.5937 |
| work_rss_mib | 0 | 0.409091 |
