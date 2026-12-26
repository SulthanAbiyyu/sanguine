---
schema: sanguine-bench/v1
case: r_regression
module: feature_selection
features: feature_selection.r_regression
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.63e-16
max_rel_error: 1.63e-16
heap_allocs_per_run: 29
heap_bytes_per_run: 532792
---

# r_regression

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 549 | 0.547125 | 0.492208 | 0.577917 | 1.07031 | 195.837 | 26.004 | 3.54313 | 22.7969 | 0.859375 |
| sklearn | 243 | 1.22188 | 1.17458 | 1.34842 | 1.13845 | 91.9645 | 21.5807 | 4.26668 | 164.922 | 0 |
| sklearn_1t | 159 | 1.38233 | 1.19054 | 4.44408 | 2.75586 | 145.851 | 22.5367 | 8.94168 | 168.859 | 3.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.23326 | 2.52654 |
| cpu_ms | 1.06366 | 2.57482 |
| minstructions | 0.829898 | 0.866664 |
| peak_rss_mib | 7.23441 | 7.40713 |
| work_rss_mib | 0 | 4.36364 |
