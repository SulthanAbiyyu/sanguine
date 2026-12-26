---
schema: sanguine-bench/v1
case: RidgeClassifierCV
module: linear_model
features: linear_model.RidgeClassifierCV
workload: 20000 rows, 50 columns, 4 classes, 5 penalties
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.86e-15
max_rel_error: 2.86e-15
heap_allocs_per_run: 195
heap_bytes_per_run: 3267552
---

# RidgeClassifierCV

20000 rows, 50 columns, 4 classes, 5 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 94 | 3.19796 | 3.15817 | 3.24812 | 3.19031 | 99.6126 | 60.8826 | 11.2907 | 16.0625 | 1.73438 |
| sklearn | 30 | 10.1477 | 9.96687 | 10.8001 | 8.95658 | 87.4703 | 144.116 | 36.7581 | 171.5 | 23.4844 |
| sklearn_1t | 30 | 10.1527 | 9.80975 | 10.4855 | 8.62277 | 84.6313 | 146.736 | 36.4367 | 171.312 | 23.2812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.17318 | 3.17475 |
| cpu_ms | 2.80744 | 2.70281 |
| minstructions | 2.36711 | 2.41014 |
| peak_rss_mib | 10.677 | 10.6654 |
| work_rss_mib | 13.5405 | 13.4234 |
