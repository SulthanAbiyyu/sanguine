---
schema: sanguine-bench/v1
case: ExtraTreesRegressor
module: ensemble
features: ensemble.ExtraTreesRegressor
workload: 10000 rows, 20 columns, 100 trees, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 18035
heap_bytes_per_run: 55817096
---

# ExtraTreesRegressor

10000 rows, 20 columns, 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 430.065 | 387.456 | 461.451 | 3632.31 | 853.137 | 30323.9 | 11065.4 | 263.75 | 255.422 |
| sklearn | 5 | 3150.05 | 2800.01 | 3349.11 | 2979.88 | 97.0785 | 29574.8 | 11452 | 474.547 | 320.031 |
| sklearn_1t | 5 | 2865.98 | 2779.74 | 2990.24 | 2822.86 | 98.3693 | 29553 | 11290.7 | 475.562 | 319.609 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.3246 | 6.66407 |
| cpu_ms | 0.82038 | 0.777153 |
| minstructions | 0.975296 | 0.974576 |
| peak_rss_mib | 1.79923 | 1.80308 |
| work_rss_mib | 1.25295 | 1.2513 |
