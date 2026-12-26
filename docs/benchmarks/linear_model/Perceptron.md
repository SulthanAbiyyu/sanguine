---
schema: sanguine-bench/v1
case: Perceptron
module: linear_model
features: linear_model.Perceptron
workload: 20000 rows, 20 columns, 2 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.28e-13
max_rel_error: 2.2e-14
heap_allocs_per_run: 59
heap_bytes_per_run: 1067816
---

# Perceptron

20000 rows, 20 columns, 2 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 218 | 1.37773 | 1.29842 | 1.4185 | 1.37755 | 99.9034 | 32.4605 | 5.55358 | 10.2188 | 0.40625 |
| sklearn | 106 | 2.72119 | 2.66958 | 3.48667 | 2.31871 | 81.4907 | 53.278 | 9.78923 | 143.594 | 0.046875 |
| sklearn_1t | 110 | 2.73392 | 2.67967 | 2.85925 | 2.30445 | 84.0821 | 53.3318 | 9.9976 | 143.688 | 0.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.97512 | 1.98436 |
| cpu_ms | 1.68322 | 1.67286 |
| minstructions | 1.64132 | 1.64298 |
| peak_rss_mib | 14.052 | 14.0612 |
| work_rss_mib | 0.115385 | 0.307692 |
