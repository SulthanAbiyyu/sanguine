---
schema: sanguine-bench/v1
case: sparse_Pipeline
module: pipeline
features: pipeline.Pipeline
workload: 50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Normalizer
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 50
heap_bytes_per_run: 142551120
---

# sparse_Pipeline

50000 rows, 5000 columns, 50 values a row, MaxAbsScaler and Normalizer

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 30 | 10.0328 | 9.93525 | 11.1544 | 10.2388 | 100.092 | 245.492 | 40.6573 | 172.5 | 58.3438 |
| sklearn | 15 | 21.0439 | 20.8175 | 22.5577 | 17.6881 | 83.4646 | 326.848 | 75.9175 | 271.484 | 19.2812 |
| sklearn_1t | 15 | 20.9255 | 20.8408 | 22.366 | 17.4904 | 83.0882 | 327.855 | 75.1844 | 271.5 | 19.3906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.09752 | 2.08571 |
| cpu_ms | 1.72756 | 1.70824 |
| minstructions | 1.3314 | 1.3355 |
| peak_rss_mib | 1.57382 | 1.57391 |
| work_rss_mib | 0.330477 | 0.332351 |
