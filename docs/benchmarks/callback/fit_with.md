---
schema: sanguine-bench/v1
case: fit_with
module: callback
features: callback.CallbackSupportMixin
workload: 20000 rows, 20 columns, 2 classes, tolerance 1e-8, a call after every step
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.32e-07
max_rel_error: 8.7e-08
heap_allocs_per_run: 643
heap_bytes_per_run: 3283232
---

# fit_with

20000 rows, 20 columns, 2 classes, tolerance 1e-8, a call after every step

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 105 | 2.86308 | 2.83067 | 2.90742 | 2.85758 | 99.6616 | 77.8676 | 11.2074 | 11.25 | 1.20312 |
| sklearn | 46 | 6.62231 | 6.49654 | 6.79667 | 5.2923 | 79.4962 | 89.0238 | 22.7086 | 157.734 | 0.5 |
| sklearn_1t | 45 | 6.67025 | 6.56696 | 7.10921 | 5.73007 | 84.9777 | 90.472 | 23.8453 | 157.688 | 0.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.313 | 2.32974 |
| cpu_ms | 1.85202 | 2.00521 |
| minstructions | 1.14327 | 1.16187 |
| peak_rss_mib | 14.0208 | 14.0167 |
| work_rss_mib | 0.415584 | 0.467532 |
