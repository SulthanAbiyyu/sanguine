---
schema: sanguine-bench/v1
case: quantile_transform
module: preprocessing
features: preprocessing.quantile_transform
workload: 20000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 47
heap_bytes_per_run: 3903176
---

# quantile_transform

20000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 69 | 4.25033 | 4.22379 | 4.63213 | 4.3157 | 98.9538 | 109.863 | 17.016 | 12 | 4.3125 |
| sklearn | 16 | 18.9579 | 18.5872 | 19.6105 | 14.0788 | 74.0364 | 86.2108 | 62.6607 | 138.406 | 2.67188 |
| sklearn_1t | 16 | 18.7359 | 18.4937 | 19.2273 | 14.1761 | 75.5063 | 83.9114 | 63.6306 | 138.312 | 3.07812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.46032 | 4.4081 |
| cpu_ms | 3.26222 | 3.28478 |
| minstructions | 0.78471 | 0.76378 |
| peak_rss_mib | 11.5339 | 11.526 |
| work_rss_mib | 0.619565 | 0.713768 |
