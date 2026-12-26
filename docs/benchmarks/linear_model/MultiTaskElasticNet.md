---
schema: sanguine-bench/v1
case: MultiTaskElasticNet
module: linear_model
features: linear_model.MultiTaskElasticNet
workload: 20000 rows, 50 columns, 4 targets, tolerance 1e-10
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 7.59e-13
max_rel_error: 2.18e-13
heap_allocs_per_run: 112
heap_bytes_per_run: 2382440
---

# MultiTaskElasticNet

20000 rows, 50 columns, 4 targets, tolerance 1e-10

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 183 | 1.64187 | 1.6195 | 1.67413 | 1.64186 | 99.8018 | 43.5428 | 5.82319 | 15.7188 | 0.96875 |
| sklearn | 79 | 3.73742 | 3.57983 | 4.38604 | 3.08116 | 80.784 | 40.063 | 13.0898 | 154.938 | 7.79688 |
| sklearn_1t | 77 | 3.78283 | 3.57954 | 4.55621 | 3.35012 | 85.3901 | 41.661 | 13.9162 | 154.938 | 7.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.27631 | 2.30397 |
| cpu_ms | 1.87663 | 2.04044 |
| minstructions | 0.920082 | 0.956782 |
| peak_rss_mib | 9.85686 | 9.85686 |
| work_rss_mib | 8.04839 | 8.06452 |
