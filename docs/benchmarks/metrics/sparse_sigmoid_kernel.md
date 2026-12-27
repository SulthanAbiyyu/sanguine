---
schema: sanguine-bench/v1
case: sparse_sigmoid_kernel
module: metrics
features: metrics.pairwise.sigmoid_kernel
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_sigmoid_kernel

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 38 | 7.91719 | 6.32067 | 10.0162 | 48.1526 | 602.597 | 308.942 | 94.075 | 86.7344 | 72.4062 |
| sklearn | 8 | 34.595 | 33.8747 | 65.3401 | 26.3876 | 67.8281 | 231.203 | 29.7798 | 211.984 | 63.5156 |
| sklearn_1t | 9 | 38.0299 | 33.8059 | 44.0765 | 26.2601 | 69.2901 | 211.779 | 31.5554 | 209.562 | 60.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.3696 | 4.80346 |
| cpu_ms | 0.547998 | 0.545351 |
| minstructions | 0.748369 | 0.685496 |
| peak_rss_mib | 2.44406 | 2.41614 |
| work_rss_mib | 0.877212 | 0.83729 |
