---
schema: sanguine-bench/v1
case: sgd_many
module: linear_model
features: linear_model.SGDClassifier
workload: 20000 rows, 20 columns, 6 classes, logistic loss
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.92e-13
max_rel_error: 7.01e-14
heap_allocs_per_run: 88
heap_bytes_per_run: 1078320
---

# sgd_many

20000 rows, 20 columns, 6 classes, logistic loss

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 23 | 13.0773 | 11.9633 | 14.8008 | 62.6346 | 473.087 | 852.548 | 228.746 | 15.3594 | 5.625 |
| sklearn | 5 | 65.4485 | 65.437 | 65.6239 | 55.2642 | 84.3996 | 1049.11 | 237.056 | 143.703 | 0.03125 |
| sklearn_1t | 5 | 65.2677 | 65.1644 | 65.5079 | 59.7175 | 91.4409 | 1069.56 | 248.05 | 143.734 | 0.09375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.00473 | 4.9909 |
| cpu_ms | 0.882326 | 0.953426 |
| minstructions | 1.23056 | 1.25454 |
| peak_rss_mib | 9.35605 | 9.35809 |
| work_rss_mib | 0.00555556 | 0.0166667 |
