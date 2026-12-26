---
schema: sanguine-bench/v1
case: maxabs_scale
module: preprocessing
features: preprocessing.maxabs_scale
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 12
heap_bytes_per_run: 3201584
---

# maxabs_scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 674 | 0.442916 | 0.437167 | 0.46225 | 0.444796 | 99.9507 | 14.8355 | 1.79451 | 15.5312 | 6.35938 |
| sklearn | 458 | 0.651479 | 0.638709 | 0.68075 | 0.538412 | 82.1992 | 14.5264 | 2.33395 | 143.922 | 5.90625 |
| sklearn_1t | 459 | 0.649666 | 0.639334 | 0.675875 | 0.526448 | 80.5232 | 14.5081 | 2.2837 | 144.109 | 6.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.47088 | 1.46679 |
| cpu_ms | 1.21047 | 1.18357 |
| minstructions | 0.979167 | 0.977932 |
| peak_rss_mib | 9.2666 | 9.27867 |
| work_rss_mib | 0.928747 | 0.963145 |
