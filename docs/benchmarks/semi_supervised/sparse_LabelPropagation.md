---
schema: sanguine-bench/v1
case: sparse_LabelPropagation
module: semi_supervised
features: semi_supervised.LabelPropagation
workload: 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.39e-16
max_rel_error: 1.39e-16
heap_allocs_per_run: 652
heap_bytes_per_run: 113254224
---

# sparse_LabelPropagation

2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 22 | 13.3977 | 13.1987 | 15.2046 | 57.327 | 415.915 | 795.862 | 192.417 | 95.7031 | 85.9844 |
| sklearn | 9 | 37.1118 | 36.717 | 37.352 | 30.5004 | 82.2437 | 698.642 | 131.827 | 170.953 | 30.8438 |
| sklearn_1t | 9 | 36.9654 | 36.5287 | 38.2595 | 31.0361 | 83.7071 | 698.44 | 132.6 | 170.938 | 30.8906 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.77001 | 2.75908 |
| cpu_ms | 0.532042 | 0.541387 |
| minstructions | 0.877843 | 0.877589 |
| peak_rss_mib | 1.78629 | 1.78612 |
| work_rss_mib | 0.358713 | 0.359259 |
