---
schema: sanguine-bench/v1
case: LedoitWolf
module: covariance
features: covariance.LedoitWolf
workload: 20000 rows, 60 columns, with the precision
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.61e-14
max_rel_error: 2.61e-14
heap_allocs_per_run: 456
heap_bytes_per_run: 811592
---

# LedoitWolf

20000 rows, 60 columns, with the precision

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 351 | 0.820958 | 0.73675 | 1.12575 | 1.42946 | 167.161 | 25.5808 | 4.79328 | 18 | 2.625 |
| sklearn | 101 | 2.94283 | 2.88075 | 3.14087 | 2.61327 | 87.9035 | 45.2052 | 9.98609 | 177.594 | 18.3906 |
| sklearn_1t | 102 | 2.93585 | 2.89196 | 3.05079 | 2.28923 | 77.5253 | 43.4573 | 9.85317 | 177.703 | 18.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.58463 | 3.57613 |
| cpu_ms | 1.82815 | 1.60146 |
| minstructions | 1.76715 | 1.69883 |
| peak_rss_mib | 9.86632 | 9.8724 |
| work_rss_mib | 7.00595 | 7.10119 |
