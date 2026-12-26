---
schema: sanguine-bench/v1
case: SGDRegressor
module: linear_model
features: linear_model.SGDRegressor
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.78e-15
max_rel_error: 6.67e-16
heap_allocs_per_run: 25
heap_bytes_per_run: 532064
---

# SGDRegressor

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 98 | 3.07633 | 3.067 | 3.11779 | 3.07752 | 99.8063 | 58.7747 | 12.4247 | 9.95312 | 0.453125 |
| sklearn | 54 | 5.54419 | 5.49904 | 5.67846 | 4.34224 | 78.1433 | 118.035 | 19.1239 | 143.609 | 0.0625 |
| sklearn_1t | 55 | 5.54925 | 5.51117 | 5.626 | 4.40195 | 79.2617 | 117.644 | 19.4092 | 143.562 | 0.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.80221 | 1.80385 |
| cpu_ms | 1.41096 | 1.43036 |
| minstructions | 2.00825 | 2.0016 |
| peak_rss_mib | 14.4286 | 14.4239 |
| work_rss_mib | 0.137931 | 0.344828 |
