---
schema: sanguine-bench/v1
case: new_pipeline
module: pipeline
features: pipeline.make_pipeline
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

# new_pipeline

50000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 210 | 1.4299 | 1.42425 | 1.44621 | 1.43162 | 99.888 | 50.9609 | 5.79402 | 21.6719 | 11.7031 |
| sklearn | 79 | 3.82975 | 3.71862 | 3.9865 | 3.80334 | 98.9423 | 90.7145 | 15.4853 | 155.656 | 11.625 |
| sklearn_1t | 79 | 3.811 | 3.71287 | 4.08 | 3.83423 | 100.005 | 91.5142 | 15.284 | 156 | 12.2031 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.67834 | 2.66523 |
| cpu_ms | 2.65667 | 2.67824 |
| minstructions | 1.78008 | 1.79577 |
| peak_rss_mib | 7.18241 | 7.19827 |
| work_rss_mib | 0.993324 | 1.04272 |
