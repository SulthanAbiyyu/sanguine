---
schema: sanguine-bench/v1
case: CallbackContext
module: callback
features: callback.CallbackContext
workload: 100 tasks with 100 tasks inside each
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 20102
heap_bytes_per_run: 643328
---

# CallbackContext

100 tasks with 100 tasks inside each

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1147 | 0.261542 | 0.2565 | 0.270042 | 0.260528 | 99.5951 | 7.38814 | 1.05349 | 6.54688 | 0.21875 |
| sklearn | 42 | 7.17263 | 6.9765 | 7.27879 | 5.57547 | 78.055 | 160.425 | 24.6742 | 154.25 | 0 |
| sklearn_1t | 43 | 7.08763 | 6.90217 | 7.22288 | 5.33639 | 75.3598 | 160.285 | 23.6326 | 154.219 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 27.4244 | 27.0994 |
| cpu_ms | 21.4006 | 20.483 |
| minstructions | 21.7138 | 21.695 |
| peak_rss_mib | 23.5609 | 23.5561 |
| work_rss_mib | 0 | 0 |
