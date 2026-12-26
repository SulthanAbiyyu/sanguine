---
schema: sanguine-bench/v1
case: FitCallback
module: callback
features: callback.FitCallback
workload: 100 tasks with 100 tasks inside each
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 10102
heap_bytes_per_run: 323328
---

# FitCallback

100 tasks with 100 tasks inside each

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2149 | 0.135834 | 0.135208 | 0.151083 | 0.138571 | 99.2669 | 3.90969 | 0.55634 | 6.64062 | 0.328125 |
| sklearn | 12 | 26.346 | 26.1085 | 26.9022 | 6.58838 | 24.9662 | 614.34 | 53.4506 | 154.359 | 0 |
| sklearn_1t | 12 | 26.8882 | 26.4432 | 27.5457 | 7.49554 | 27.8608 | 621.657 | 55.0669 | 154.234 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 193.957 | 197.949 |
| cpu_ms | 47.5453 | 54.0918 |
| minstructions | 157.133 | 159.004 |
| peak_rss_mib | 23.2447 | 23.2259 |
| work_rss_mib | 0 | 0 |
