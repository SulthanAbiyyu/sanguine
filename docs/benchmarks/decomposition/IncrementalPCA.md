---
schema: sanguine-bench/v1
case: IncrementalPCA
module: decomposition
features: decomposition.IncrementalPCA
workload: 20000 rows, 60 columns, 5 directions, fit and transform
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 3.88e-13
max_rel_error: 1.93e-13
heap_allocs_per_run: 29414
heap_bytes_per_run: 77788504
---

# IncrementalPCA

20000 rows, 60 columns, 5 directions, fit and transform

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 32 | 9.55181 | 9.43867 | 9.79521 | 11.1799 | 116.747 | 206.104 | 39.0784 | 22.8594 | 6.6875 |
| sklearn | 6 | 53.5098 | 53.3186 | 53.7636 | 45.1967 | 84.477 | 595.171 | 165.664 | 172.406 | 3.9375 |
| sklearn_1t | 6 | 53.5869 | 53.371 | 53.7711 | 45.2586 | 84.4546 | 598.307 | 166.672 | 172.312 | 3.96875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.60206 | 5.61013 |
| cpu_ms | 4.04266 | 4.04819 |
| minstructions | 2.88771 | 2.90293 |
| peak_rss_mib | 7.54204 | 7.53794 |
| work_rss_mib | 0.588785 | 0.593458 |
