---
schema: sanguine-bench/v1
case: Hyperparameter
module: gaussian_process
features: gaussian_process.kernels.Hyperparameter
workload: 1000 numbers, built and taken as logarithms with their ranges
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 8.88e-16
max_rel_error: 1.49e-16
heap_allocs_per_run: 9
heap_bytes_per_run: 16448
---

# Hyperparameter

1000 numbers, built and taken as logarithms with their ranges

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.021167 | 0.020958 | 0.021333 | 0.0209212 | 98.4717 | 0.439894 | 0.0498934 | 7 | 0.734375 |
| sklearn | 185 | 1.67588 | 1.451 | 1.75829 | 0 | 0 | 27.0884 | 3.47339 | 153.828 | 0 |
| sklearn_1t | 191 | 1.57508 | 1.53492 | 1.61629 | 0 | 0 | 27.0791 | 3.72471 | 153.891 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 79.174 | 74.4122 |
| cpu_ms | 0 | 0 |
| minstructions | 61.5793 | 61.5582 |
| peak_rss_mib | 21.9754 | 21.9844 |
| work_rss_mib | 0 | 0 |
