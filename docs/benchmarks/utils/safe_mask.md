---
schema: sanguine-bench/v1
case: safe_mask
module: utils
features: utils.safe_mask
workload: A million rows, of which 40% stay
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 19
heap_bytes_per_run: 16388752
---

# safe_mask

A million rows, of which 40% stay

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 126 | 2.38158 | 2.33371 | 2.46279 | 2.38759 | 99.9289 | 11.4663 | 9.63484 | 24.4531 | 9.34375 |
| sklearn | 98 | 3.05867 | 3.01746 | 3.19783 | 2.34466 | 76.1748 | 27.1967 | 10.66 | 175.562 | 13.5625 |
| sklearn_1t | 98 | 3.05615 | 3.02679 | 3.1715 | 2.23973 | 72.9332 | 25.7334 | 10.2134 | 175.641 | 12.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.2843 | 1.28324 |
| cpu_ms | 0.982018 | 0.93807 |
| minstructions | 2.37189 | 2.24427 |
| peak_rss_mib | 7.17955 | 7.18275 |
| work_rss_mib | 1.45151 | 1.37793 |
