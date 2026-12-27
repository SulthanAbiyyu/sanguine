---
schema: sanguine-bench/v1
case: sparse_Ridge
module: linear_model
features: linear_model.Ridge
workload: 10000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.28e-13
max_rel_error: 5.2e-14
heap_allocs_per_run: 244
heap_bytes_per_run: 7236344
---

# sparse_Ridge

10000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 21 | 13.9285 | 13.7362 | 14.8947 | 14.2275 | 99.5731 | 376.465 | 42.5769 | 22.4531 | 0.453125 |
| sklearn | 19 | 15.9809 | 15.8647 | 16.2627 | 1.3583 | 8.48843 | 291.77 | 51.3199 | 158.422 | 1.65625 |
| sklearn_1t | 21 | 14.9113 | 14.7604 | 15.0455 | 0 | 0 | 291.678 | 52.5397 | 158.453 | 1.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.14735 | 1.07056 |
| cpu_ms | 0.0954697 | 0 |
| minstructions | 0.775027 | 0.774782 |
| peak_rss_mib | 7.05567 | 7.05706 |
| work_rss_mib | 3.65517 | 4.13793 |
