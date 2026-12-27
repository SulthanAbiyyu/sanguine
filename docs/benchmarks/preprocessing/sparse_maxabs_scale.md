---
schema: sanguine-bench/v1
case: sparse_maxabs_scale
module: preprocessing
features: preprocessing.maxabs_scale
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 16
heap_bytes_per_run: 40571200
---

# sparse_maxabs_scale

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 64 | 4.475 | 4.07033 | 5.70446 | 4.67963 | 99.7245 | 112.696 | 18.5303 | 133.562 | 19.4062 |
| sklearn | 16 | 18.9938 | 18.2281 | 21.8054 | 16.8151 | 87.9459 | 284.31 | 69.8693 | 272.062 | 19.3438 |
| sklearn_1t | 16 | 18.9052 | 18.1665 | 20.3124 | 16.0181 | 84.3345 | 284.228 | 67.1743 | 271.812 | 19.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.24443 | 4.22463 |
| cpu_ms | 3.59324 | 3.42293 |
| minstructions | 2.52282 | 2.52208 |
| peak_rss_mib | 2.03697 | 2.0351 |
| work_rss_mib | 0.996779 | 0.982287 |
