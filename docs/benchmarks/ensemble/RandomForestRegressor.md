---
schema: sanguine-bench/v1
case: RandomForestRegressor
module: ensemble
features: ensemble.RandomForestRegressor
workload: 10000 rows, 20 columns, 100 trees, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 262801
heap_bytes_per_run: 136601096
---

# RandomForestRegressor

10000 rows, 20 columns, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 349.211 | 268.848 | 648.101 | 2477.74 | 635.824 | 29867.8 | 7759.96 | 163.031 | 154.734 |
| sklearn | 5 | 9237.19 | 9186.28 | 10113.3 | 9414.49 | 99.3765 | 86005.3 | 37063.9 | 297.203 | 142.109 |
| sklearn_1t | 5 | 9371.3 | 9123.76 | 9630.94 | 9262.87 | 99.1166 | 85984.7 | 37000.5 | 297.297 | 141.812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 26.4516 | 26.8356 |
| cpu_ms | 3.79962 | 3.73843 |
| minstructions | 2.87953 | 2.87884 |
| peak_rss_mib | 1.82298 | 1.82356 |
| work_rss_mib | 0.918409 | 0.91649 |
