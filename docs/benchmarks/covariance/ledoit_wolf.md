---
schema: sanguine-bench/v1
case: ledoit_wolf
module: covariance
features: covariance.ledoit_wolf
workload: 20000 rows, 60 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 6.04e-14
max_rel_error: 1.22e-14
heap_allocs_per_run: 43
heap_bytes_per_run: 222064
---

# ledoit_wolf

20000 rows, 60 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 444 | 0.682146 | 0.599375 | 0.709417 | 1.21593 | 179.927 | 22.8846 | 4.00505 | 16.7656 | 1.40625 |
| sklearn | 112 | 2.67712 | 2.61871 | 2.78108 | 2.35779 | 87.7543 | 38.6507 | 8.96196 | 177.406 | 18.3281 |
| sklearn_1t | 112 | 2.66863 | 2.61667 | 2.76613 | 2.04145 | 76.0929 | 38.643 | 8.88753 | 177.328 | 18.3281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.92457 | 3.91211 |
| cpu_ms | 1.93907 | 1.67892 |
| minstructions | 1.68894 | 1.68861 |
| peak_rss_mib | 10.5815 | 10.5769 |
| work_rss_mib | 13.0333 | 13.0333 |
