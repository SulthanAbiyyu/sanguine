---
schema: sanguine-bench/v1
case: targets_RandomForestRegressor
module: ensemble
features: ensemble.RandomForestRegressor
workload: 10000 rows, 20 columns, 3 targets, 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 257851
heap_bytes_per_run: 105978984
---

# targets_RandomForestRegressor

10000 rows, 20 columns, 3 targets, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 336.868 | 330.476 | 346.7 | 3121.87 | 921.445 | 44265.9 | 9747.77 | 200.359 | 191.812 |
| sklearn | 5 | 7003.09 | 6957.3 | 7027.99 | 6979.48 | 99.6716 | 72251.9 | 28076.8 | 303.156 | 163.391 |
| sklearn_1t | 5 | 7011.61 | 6930.25 | 7057.11 | 6959.56 | 99.5339 | 72257.6 | 27987.1 | 302.938 | 163.188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 20.7888 | 20.8141 |
| cpu_ms | 2.23568 | 2.22929 |
| minstructions | 1.63222 | 1.63235 |
| peak_rss_mib | 1.51306 | 1.51197 |
| work_rss_mib | 0.851825 | 0.850766 |
