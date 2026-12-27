---
schema: sanguine-bench/v1
case: sparse_linear_kernel
module: metrics
features: metrics.pairwise.linear_kernel
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_linear_kernel

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 87 | 3.20967 | 2.46267 | 5.58929 | 10.9051 | 314.348 | 52.508 | 23.419 | 85.875 | 71.9844 |
| sklearn | 36 | 8.13477 | 7.93042 | 9.529 | 26.3286 | 314.147 | 43.4314 | 10.6286 | 209.688 | 61.8594 |
| sklearn_1t | 37 | 8.0855 | 7.84837 | 9.69775 | 23.8863 | 288.147 | 39.6363 | 6.25774 | 209.734 | 60.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.53446 | 2.51911 |
| cpu_ms | 2.41435 | 2.19038 |
| minstructions | 0.827139 | 0.754862 |
| peak_rss_mib | 2.44178 | 2.44232 |
| work_rss_mib | 0.859344 | 0.842414 |
