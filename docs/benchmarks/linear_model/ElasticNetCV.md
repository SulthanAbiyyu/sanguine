---
schema: sanguine-bench/v1
case: ElasticNetCV
module: linear_model
features: linear_model.ElasticNetCV
workload: 5000 rows, 50 columns, 5 splits, 100 penalties, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.26e-10
max_rel_error: 9.1e-11
heap_allocs_per_run: 3295
heap_bytes_per_run: 14254048
---

# ElasticNetCV

5000 rows, 50 columns, 5 splits, 100 penalties, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 62 | 4.85679 | 4.81625 | 4.91638 | 4.8477 | 99.7079 | 97.0772 | 18.4088 | 10.4375 | 2.14062 |
| sklearn | 32 | 9.48694 | 9.38833 | 9.97592 | 8.05833 | 84.2018 | 141.663 | 30.7615 | 145.641 | 4.4375 |
| sklearn_1t | 31 | 9.68538 | 9.52075 | 10.1792 | 8.04531 | 82.7292 | 145.061 | 30.7286 | 145.469 | 4.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.95333 | 1.99419 |
| cpu_ms | 1.6623 | 1.65961 |
| minstructions | 1.45928 | 1.49428 |
| peak_rss_mib | 13.9536 | 13.9371 |
| work_rss_mib | 2.07299 | 1.9927 |
