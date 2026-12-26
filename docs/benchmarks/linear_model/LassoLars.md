---
schema: sanguine-bench/v1
case: LassoLars
module: linear_model
features: linear_model.LassoLars
workload: 20000 rows, 100 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.51e-14
max_rel_error: 1.48e-14
heap_allocs_per_run: 465
heap_bytes_per_run: 1339744
---

# LassoLars

20000 rows, 100 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 139 | 2.14717 | 2.12696 | 2.26679 | 2.16475 | 99.6081 | 49.7358 | 8.27003 | 22.7344 | 1.01562 |
| sklearn | 54 | 5.64565 | 5.5015 | 5.74629 | 4.67969 | 82.9028 | 83.0316 | 18.7016 | 170.797 | 16.1875 |
| sklearn_1t | 54 | 5.60156 | 5.49654 | 5.80663 | 5.11627 | 90.9456 | 85.2155 | 19.7991 | 171.016 | 16.4531 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.62935 | 2.60882 |
| cpu_ms | 2.16177 | 2.36345 |
| minstructions | 1.66945 | 1.71336 |
| peak_rss_mib | 7.51271 | 7.52234 |
| work_rss_mib | 15.9385 | 16.2 |
