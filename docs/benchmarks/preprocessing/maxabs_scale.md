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
| sanguine | 582 | 0.514333 | 0.505875 | 0.523959 | 0.51637 | 100.122 | 13.6793 | 2.08697 | 15.6406 | 6.40625 |
| sklearn | 402 | 0.659229 | 0.642083 | 1.30067 | 0.765414 | 102.393 | 14.7714 | 3.00981 | 150.062 | 6.95312 |
| sklearn_1t | 455 | 0.648334 | 0.64 | 0.666041 | 0.946331 | 143.49 | 14.8691 | 3.52232 | 150.078 | 7.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.28172 | 1.26053 |
| cpu_ms | 1.4823 | 1.83266 |
| minstructions | 1.07984 | 1.08698 |
| peak_rss_mib | 9.59441 | 9.5954 |
| work_rss_mib | 1.08537 | 1.09756 |
