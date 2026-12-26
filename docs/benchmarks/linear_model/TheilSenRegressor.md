---
schema: sanguine-bench/v1
case: TheilSenRegressor
module: linear_model
features: linear_model.TheilSenRegressor
workload: 1000 rows, 5 columns, 10000 groups
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.47e-14
max_rel_error: 4.88e-15
heap_allocs_per_run: 90028
heap_bytes_per_run: 165047304
---

# TheilSenRegressor

1000 rows, 5 columns, 10000 groups

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 57.1496 | 56.8435 | 57.3606 | 57.0067 | 99.7745 | 901.589 | 230.381 | 7.01562 | 0.78125 |
| sklearn | 5 | 144.959 | 144.658 | 157.676 | 138.92 | 93.379 | 2461.07 | 568.579 | 220.812 | 79.2656 |
| sklearn_1t | 5 | 144.694 | 143.993 | 145.182 | 139.908 | 96.7345 | 2458.4 | 571.039 | 221.344 | 79.7812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.53648 | 2.53184 |
| cpu_ms | 2.43691 | 2.45423 |
| minstructions | 2.72971 | 2.72675 |
| peak_rss_mib | 31.4744 | 31.5501 |
| work_rss_mib | 101.46 | 102.12 |
