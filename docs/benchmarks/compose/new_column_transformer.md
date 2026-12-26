---
schema: sanguine-bench/v1
case: new_column_transformer
module: compose
features: compose.make_column_transformer
workload: 50000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5.77e-15
max_rel_error: 2.12e-15
heap_allocs_per_run: 28
heap_bytes_per_run: 11201144
---

# new_column_transformer

50000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 280 | 1.11662 | 1.00608 | 1.12771 | 1.06917 | 99.7822 | 33.5451 | 4.32554 | 21.7344 | 11.7656 |
| sklearn | 245 | 1.21683 | 1.18475 | 1.28662 | 1.00861 | 82.1462 | 20.4861 | 4.44031 | 156.359 | 13.3281 |
| sklearn_1t | 246 | 1.21181 | 1.18321 | 1.27742 | 1.15173 | 94.1068 | 20.2309 | 4.68734 | 156.531 | 13.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.08974 | 1.08525 |
| cpu_ms | 0.943364 | 1.07722 |
| minstructions | 0.610701 | 0.603096 |
| peak_rss_mib | 7.1941 | 7.20201 |
| work_rss_mib | 1.1328 | 1.13015 |
