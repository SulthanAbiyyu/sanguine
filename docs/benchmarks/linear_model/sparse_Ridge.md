---
schema: sanguine-bench/v1
case: sparse_Ridge
module: linear_model
features: linear_model.Ridge
workload: 10000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 7.11e-14
max_rel_error: 4.26e-14
heap_allocs_per_run: 244
heap_bytes_per_run: 7236344
---

# sparse_Ridge

10000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 29 | 10.4855 | 10.4243 | 10.5288 | 10.4747 | 99.9288 | 327.717 | 42.3134 | 22.5 | 0.46875 |
| sklearn | 19 | 14.9827 | 14.7179 | 20.1421 | 13.5209 | 85.2375 | 298.486 | 53.9285 | 160.453 | 2.32812 |
| sklearn_1t | 21 | 14.8643 | 14.7238 | 14.9857 | 13.5013 | 90.851 | 306.283 | 54.9648 | 160.328 | 2.01562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.4289 | 1.41761 |
| cpu_ms | 1.29082 | 1.28894 |
| minstructions | 0.910804 | 0.934597 |
| peak_rss_mib | 7.13125 | 7.12569 |
| work_rss_mib | 4.96667 | 4.3 |
