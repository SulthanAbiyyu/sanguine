---
schema: sanguine-bench/v1
case: CalibratedClassifierCV
module: calibration
features: calibration.CalibratedClassifierCV
workload: 20000 rows, 20 columns, 2 classes, LogisticRegression, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 2.43e-08
max_rel_error: 2.43e-08
heap_allocs_per_run: 4028
heap_bytes_per_run: 50766728
---

# CalibratedClassifierCV

20000 rows, 20 columns, 2 classes, LogisticRegression, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 18.7529 | 18.684 | 19.0035 | 18.7741 | 100.007 | 526.715 | 74.8275 | 15.0781 | 5 |
| sklearn | 10 | 32.5055 | 32.3412 | 32.8322 | 26.1393 | 80.3848 | 537.254 | 108.728 | 157.875 | 1.10938 |
| sklearn_1t | 10 | 32.4474 | 31.9801 | 33.1131 | 26.0987 | 80.2377 | 540.375 | 109.081 | 157.922 | 1.07812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.73336 | 1.73026 |
| cpu_ms | 1.39231 | 1.39015 |
| minstructions | 1.02001 | 1.02594 |
| peak_rss_mib | 10.4705 | 10.4736 |
| work_rss_mib | 0.221875 | 0.215625 |
