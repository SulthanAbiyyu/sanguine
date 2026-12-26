---
schema: sanguine-bench/v1
case: make_friedman1
module: datasets
features: datasets.make_friedman1
workload: 1000000 rows, 10 columns, noise
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.55e-15
max_rel_error: 2.37e-16
heap_allocs_per_run: 270
heap_bytes_per_run: 128784936
---

# make_friedman1

1000000 rows, 10 columns, noise

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 11 | 28.3755 | 28.2815 | 29.0167 | 28.8502 | 101.497 | 773.193 | 116.61 | 120.453 | 114.328 |
| sklearn | 7 | 46.2157 | 45.3657 | 47.8095 | 43.0595 | 92.7223 | 983.023 | 179.849 | 242.938 | 98.2656 |
| sklearn_1t | 7 | 45.6423 | 45.4582 | 46.0381 | 39.7071 | 86.9231 | 978.66 | 170.474 | 242.859 | 98.1719 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.62872 | 1.60851 |
| cpu_ms | 1.49252 | 1.37632 |
| minstructions | 1.27138 | 1.26574 |
| peak_rss_mib | 2.01686 | 2.01621 |
| work_rss_mib | 0.859505 | 0.858685 |
