---
schema: sanguine-bench/v1
case: Pipeline
module: pipeline
features: pipeline.Pipeline
workload: 50000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 26
heap_bytes_per_run: 12002128
---

# Pipeline

50000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 209 | 1.43104 | 1.42383 | 1.45592 | 1.4378 | 100.157 | 50.9704 | 5.80382 | 21.6562 | 11.7031 |
| sklearn | 68 | 4.40169 | 4.29354 | 4.51275 | 3.64658 | 82.6505 | 103.139 | 15.8668 | 155.609 | 11.6875 |
| sklearn_1t | 69 | 4.37921 | 4.27917 | 4.47513 | 3.45666 | 78.8726 | 101.998 | 15.1285 | 155.844 | 11.75 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.07586 | 3.06016 |
| cpu_ms | 2.53621 | 2.40412 |
| minstructions | 2.02351 | 2.00112 |
| peak_rss_mib | 7.18543 | 7.19625 |
| work_rss_mib | 0.998665 | 1.00401 |
