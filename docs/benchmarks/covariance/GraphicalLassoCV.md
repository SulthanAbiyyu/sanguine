---
schema: sanguine-bench/v1
case: GraphicalLassoCV
module: covariance
features: covariance.GraphicalLassoCV
workload: 500 rows, 30 columns in a chain, 4 times 4 penalties, 5 folds, gap below 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 6.66e-15
max_rel_error: 5.22e-15
heap_allocs_per_run: 11214
heap_bytes_per_run: 8735568
---

# GraphicalLassoCV

500 rows, 30 columns in a chain, 4 times 4 penalties, 5 folds, gap below 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 18.9778 | 18.8197 | 19.2785 | 66.1779 | 348.187 | 1128.87 | 243.9 | 7.76562 | 1.40625 |
| sklearn | 5 | 433.583 | 430.365 | 436.784 | 422.491 | 97.405 | 7989.52 | 1720.43 | 151.781 | 0.515625 |
| sklearn_1t | 5 | 443.349 | 441.247 | 445.284 | 437.49 | 98.7213 | 8013.33 | 1774.58 | 151.922 | 0.640625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 22.8468 | 23.3614 |
| cpu_ms | 6.38417 | 6.61082 |
| minstructions | 7.07745 | 7.09854 |
| peak_rss_mib | 19.5453 | 19.5634 |
| work_rss_mib | 0.366667 | 0.455556 |
