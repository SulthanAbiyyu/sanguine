---
schema: sanguine-bench/v1
case: assert_all_finite
module: utils
features: utils.assert_all_finite
workload: 100000 rows, 50 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 8
heap_bytes_per_run: 2237
---

# assert_all_finite

100000 rows, 50 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 839 | 0.347958 | 0.295667 | 0.451958 | 2.05655 | 574.746 | 25.419 | 7.08564 | 45.2656 | 0.71875 |
| sklearn | 482 | 0.618291 | 0.600958 | 0.652291 | 0.435913 | 70.0668 | 20.7458 | 2.07173 | 187.281 | 0 |
| sklearn_1t | 472 | 0.615166 | 0.597958 | 0.68375 | 0.354543 | 55.7863 | 20.5822 | 1.806 | 187.328 | 0.078125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.77691 | 1.76793 |
| cpu_ms | 0.211963 | 0.172397 |
| minstructions | 0.816154 | 0.809718 |
| peak_rss_mib | 4.13738 | 4.13842 |
| work_rss_mib | 0 | 0.108696 |
