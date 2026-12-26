---
schema: sanguine-bench/v1
case: ExtraTreeRegressor
module: tree
features: tree.ExtraTreeRegressor
workload: 50000 rows, 20 columns, at least 5 rows per leaf, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.88e-16
max_rel_error: 3.6e-16
heap_allocs_per_run: 2965
heap_bytes_per_run: 14544376
---

# ExtraTreeRegressor

50000 rows, 20 columns, at least 5 rows per leaf, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 36.4937 | 36.126 | 36.919 | 67.7666 | 185.615 | 712.742 | 246.002 | 26.6875 | 11.9531 |
| sklearn | 5 | 84.1513 | 83.2898 | 85.029 | 72.2903 | 85.9066 | 866.576 | 308.042 | 162.344 | 5.40625 |
| sklearn_1t | 5 | 83.4256 | 82.5225 | 84.8801 | 75.8792 | 90.8968 | 867.205 | 319.498 | 162.375 | 5.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.30591 | 2.28603 |
| cpu_ms | 1.06675 | 1.11971 |
| minstructions | 1.21583 | 1.21672 |
| peak_rss_mib | 6.08314 | 6.08431 |
| work_rss_mib | 0.452288 | 0.470588 |
