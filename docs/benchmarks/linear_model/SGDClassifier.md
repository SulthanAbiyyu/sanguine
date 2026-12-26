---
schema: sanguine-bench/v1
case: SGDClassifier
module: linear_model
features: linear_model.SGDClassifier
workload: 20000 rows, 20 columns, 2 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.18e-14
max_rel_error: 8.05e-15
heap_allocs_per_run: 59
heap_bytes_per_run: 1067816
---

# SGDClassifier

20000 rows, 20 columns, 2 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 50 | 6.04665 | 5.93125 | 6.11546 | 6.00431 | 99.5646 | 149.086 | 24.3097 | 10.2188 | 0.46875 |
| sklearn | 27 | 11.2689 | 11.082 | 11.5078 | 9.32557 | 82.8104 | 227.691 | 40.3134 | 143.594 | 0.03125 |
| sklearn_1t | 27 | 11.3002 | 11.0764 | 11.4815 | 9.49321 | 84.0676 | 229.482 | 40.8481 | 143.688 | 0.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.86366 | 1.86884 |
| cpu_ms | 1.55315 | 1.58107 |
| minstructions | 1.52724 | 1.53926 |
| peak_rss_mib | 14.052 | 14.0612 |
| work_rss_mib | 0.0666667 | 0.266667 |
