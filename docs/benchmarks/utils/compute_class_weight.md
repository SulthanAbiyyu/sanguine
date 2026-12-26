---
schema: sanguine-bench/v1
case: compute_class_weight
module: utils
features: utils.class_weight.compute_class_weight
workload: 100000 labels, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 6
heap_bytes_per_run: 300
---

# compute_class_weight

100000 labels, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 2838 | 0.105166 | 0.102167 | 0.110209 | 0.105527 | 99.8471 | 2.10194 | 0.425143 | 7.89062 | 0.1875 |
| sklearn | 120 | 2.48946 | 2.37267 | 2.7665 | 1.92363 | 76.4464 | 34.5315 | 8.46426 | 135.859 | 0.640625 |
| sklearn_1t | 119 | 2.49383 | 2.40204 | 2.76508 | 1.90669 | 75.2883 | 33.5552 | 8.38426 | 135.891 | 0.84375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 23.6717 | 23.7133 |
| cpu_ms | 18.2287 | 18.0682 |
| minstructions | 16.4284 | 15.964 |
| peak_rss_mib | 17.2178 | 17.2218 |
| work_rss_mib | 3.41667 | 4.5 |
