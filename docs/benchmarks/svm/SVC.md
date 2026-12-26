---
schema: sanguine-bench/v1
case: SVC
module: svm
features: svm.SVC
workload: 4000 rows, 10 columns, three classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0.0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1453
heap_bytes_per_run: 32637113
---

# SVC

4000 rows, 10 columns, three classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 14 | 21.7154 | 20.6743 | 23.3362 | 88.6249 | 406.105 | 1457.49 | 310.741 | 91.4375 | 84.6406 |
| sklearn | 5 | 323.342 | 320.259 | 324.727 | 314.33 | 97.3685 | 9406.5 | 1274.62 | 179.188 | 25.375 |
| sklearn_1t | 5 | 311.707 | 310.589 | 312.367 | 300.476 | 96.4141 | 8739.32 | 1225.74 | 179.203 | 25.2344 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.89 | 14.3542 |
| cpu_ms | 3.54675 | 3.39042 |
| minstructions | 6.45392 | 5.99615 |
| peak_rss_mib | 1.95967 | 1.95984 |
| work_rss_mib | 0.299797 | 0.298135 |
