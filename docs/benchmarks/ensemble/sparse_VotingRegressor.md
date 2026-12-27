---
schema: sanguine-bench/v1
case: sparse_VotingRegressor
module: ensemble
features: ensemble.VotingRegressor
workload: 5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1270
heap_bytes_per_run: 27408832
---

# sparse_VotingRegressor

5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 48 | 6.20262 | 6.04946 | 6.78533 | 28.386 | 453.641 | 355.217 | 94.5883 | 24.6406 | 10.2812 |
| sklearn | 9 | 33.5341 | 32.8779 | 41.8912 | 30.4959 | 86.9125 | 310.339 | 124.401 | 148.203 | 0.75 |
| sklearn_1t | 9 | 33.9728 | 33.3729 | 34.6885 | 29.7051 | 87.4714 | 322.441 | 125.651 | 148.125 | 0.46875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.40643 | 5.47716 |
| cpu_ms | 1.07433 | 1.04647 |
| minstructions | 0.87366 | 0.907728 |
| peak_rss_mib | 6.01458 | 6.01141 |
| work_rss_mib | 0.0729483 | 0.0455927 |
