---
schema: sanguine-bench/v1
case: lars_path
module: linear_model
features: linear_model.lars_path
workload: 20000 rows, 100 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 8.23e-15
max_rel_error: 8.23e-15
heap_allocs_per_run: 563
heap_bytes_per_run: 1070736
---

# lars_path

20000 rows, 100 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 233 | 1.27062 | 1.25487 | 1.39154 | 1.28593 | 99.5843 | 20.7536 | 5.08991 | 23.2969 | 1.5625 |
| sklearn | 13 | 24.9834 | 23.2286 | 27.891 | 21.9023 | 87.1388 | 123.001 | 84.6174 | 170.578 | 15.9531 |
| sklearn_1t | 15 | 19.8163 | 18.6691 | 25.0866 | 16.3356 | 79.747 | 119.511 | 65.5672 | 170.281 | 15.6562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 19.6623 | 15.5957 |
| cpu_ms | 17.0322 | 12.7033 |
| minstructions | 5.92672 | 5.75856 |
| peak_rss_mib | 7.32193 | 7.30919 |
| work_rss_mib | 10.21 | 10.02 |
