---
schema: sanguine-bench/v1
case: HuberRegressor
module: linear_model
features: linear_model.HuberRegressor
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.001
max_abs_error: 4.33e-06
max_rel_error: 4.33e-06
heap_allocs_per_run: 563
heap_bytes_per_run: 18309304
---

# HuberRegressor

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 184 | 1.63335 | 1.60925 | 1.6725 | 1.63046 | 99.6696 | 33.2468 | 6.25057 | 15.1562 | 5.6875 |
| sklearn | 24 | 12.7447 | 12.6151 | 13.0511 | 10.3597 | 81.1703 | 175.828 | 43.5153 | 157.844 | 14.125 |
| sklearn_1t | 24 | 12.6514 | 12.5513 | 13.0294 | 11.1224 | 87.4942 | 179.701 | 45.5539 | 157.844 | 14.3281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.80279 | 7.74564 |
| cpu_ms | 6.35387 | 6.82161 |
| minstructions | 5.28855 | 5.40506 |
| peak_rss_mib | 10.4144 | 10.4144 |
| work_rss_mib | 2.48352 | 2.51923 |
