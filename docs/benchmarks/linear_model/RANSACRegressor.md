---
schema: sanguine-bench/v1
case: RANSACRegressor
module: linear_model
features: linear_model.RANSACRegressor
workload: 20000 rows, 5 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.44e-15
max_rel_error: 1.99e-15
heap_allocs_per_run: 217
heap_bytes_per_run: 7445320
---

# RANSACRegressor

20000 rows, 5 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 399 | 0.707959 | 0.699584 | 0.880833 | 0.7483 | 99.3847 | 18.6187 | 2.93739 | 12.4531 | 5.29688 |
| sklearn | 93 | 2.96479 | 2.80621 | 5.40942 | 2.84041 | 87.4823 | 43.1967 | 11.6142 | 144.688 | 3.15625 |
| sklearn_1t | 99 | 2.99912 | 2.828 | 3.42954 | 2.84872 | 93.6428 | 42.9222 | 11.6921 | 142.016 | 0.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.1878 | 4.2363 |
| cpu_ms | 3.79582 | 3.80692 |
| minstructions | 2.32007 | 2.30533 |
| peak_rss_mib | 11.6186 | 11.404 |
| work_rss_mib | 0.59587 | 0.106195 |
