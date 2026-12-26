---
schema: sanguine-bench/v1
case: make_classification
module: datasets
features: datasets.make_classification
workload: 100000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.44e-16
max_rel_error: 4.16e-16
heap_allocs_per_run: 76
heap_bytes_per_run: 55664144
---

# make_classification

100000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 21 | 14.0386 | 13.493 | 16.6612 | 14.636 | 100.929 | 252.118 | 58.8962 | 72.5469 | 66.4062 |
| sklearn | 11 | 27.2742 | 27.0102 | 30.2703 | 23.1847 | 83.8601 | 367.938 | 98.9704 | 219 | 74.2812 |
| sklearn_1t | 11 | 27.5254 | 26.8314 | 29.4062 | 21.0277 | 75.0691 | 366.771 | 92.191 | 218.734 | 74.1406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.9428 | 1.96069 |
| cpu_ms | 1.58409 | 1.43672 |
| minstructions | 1.45939 | 1.45476 |
| peak_rss_mib | 3.01874 | 3.01508 |
| work_rss_mib | 1.11859 | 1.11647 |
