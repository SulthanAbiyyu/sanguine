---
schema: sanguine-bench/v1
case: sparse_robust_scale
module: preprocessing
features: preprocessing.robust_scale
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 51460
heap_bytes_per_run: 154051184
---

# sparse_robust_scale

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 33.373 | 33.263 | 37.919 | 34.0752 | 100.571 | 611.514 | 137.33 | 133.609 | 19.4219 |
| sklearn | 5 | 767.929 | 761.16 | 775.529 | 758.901 | 98.8255 | 18248.3 | 3051.28 | 273.062 | 20.5469 |
| sklearn_1t | 5 | 763.746 | 761.107 | 764.999 | 759.064 | 99.4354 | 18256.4 | 3054.34 | 272.125 | 19.5781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 23.0104 | 22.8851 |
| cpu_ms | 22.2713 | 22.2761 |
| minstructions | 29.8411 | 29.8543 |
| peak_rss_mib | 2.04374 | 2.03672 |
| work_rss_mib | 1.05792 | 1.00805 |
