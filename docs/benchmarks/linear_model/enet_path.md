---
schema: sanguine-bench/v1
case: enet_path
module: linear_model
features: linear_model.enet_path
workload: 20000 rows, 100 columns, 100 penalties, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.61e-10
max_rel_error: 1.61e-10
heap_allocs_per_run: 129
heap_bytes_per_run: 412504
---

# enet_path

20000 rows, 100 columns, 100 penalties, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 144 | 2.08346 | 2.06967 | 2.11604 | 2.08014 | 99.628 | 39.838 | 8.33241 | 23.1094 | 1.375 |
| sklearn | 62 | 4.72296 | 4.44433 | 5.46237 | 4.21937 | 86.5412 | 53.9154 | 16.7694 | 170.828 | 16.2969 |
| sklearn_1t | 66 | 4.51187 | 4.38237 | 4.82283 | 4.19254 | 92.1146 | 53.3608 | 16.2791 | 170.812 | 16.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.26688 | 2.16557 |
| cpu_ms | 2.0284 | 2.0155 |
| minstructions | 1.35337 | 1.33945 |
| peak_rss_mib | 7.39216 | 7.39148 |
| work_rss_mib | 11.8523 | 11.8636 |
