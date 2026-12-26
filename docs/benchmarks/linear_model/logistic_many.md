---
schema: sanguine-bench/v1
case: logistic_many
module: linear_model
features: linear_model.LogisticRegression
workload: 20000 rows, 20 columns, 5 classes, tolerance 1e-6
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.001
max_abs_error: 0.000323
max_rel_error: 7.96e-05
heap_allocs_per_run: 2116
heap_bytes_per_run: 53233452
---

# logistic_many

20000 rows, 20 columns, 5 classes, tolerance 1e-6

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 21.5679 | 20.448 | 32.6976 | 22.1924 | 98.1745 | 302.486 | 79.1021 | 36.7656 | 26.9844 |
| sklearn | 7 | 48.0433 | 47.9685 | 48.337 | 42.1319 | 87.6605 | 861.621 | 178.201 | 144.297 | 0.703125 |
| sklearn_1t | 7 | 48.5073 | 48.2788 | 49.1308 | 43.2404 | 88.9229 | 865.116 | 179.488 | 144.859 | 1.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.22753 | 2.24905 |
| cpu_ms | 1.89848 | 1.94843 |
| minstructions | 2.84847 | 2.86002 |
| peak_rss_mib | 3.92478 | 3.94008 |
| work_rss_mib | 0.0260567 | 0.0497973 |
