---
schema: sanguine-bench/v1
case: PoissonRegressor
module: linear_model
features: linear_model.PoissonRegressor
workload: 20000 rows, 20 columns, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.73e-09
max_rel_error: 3.73e-09
heap_allocs_per_run: 344
heap_bytes_per_run: 1228256
---

# PoissonRegressor

20000 rows, 20 columns, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 242 | 1.23077 | 1.21692 | 1.29588 | 1.23868 | 99.903 | 32.2498 | 4.959 | 10.7031 | 0.9375 |
| sklearn | 147 | 1.75267 | 1.37479 | 3.55383 | 21.3084 | 1043.71 | 261.352 | 69.352 | 144.922 | 1.14062 |
| sklearn_1t | 174 | 1.55827 | 1.51188 | 2.52317 | 1.36269 | 78.8256 | 21.409 | 5.53023 | 144.484 | 0.859375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.42404 | 1.26609 |
| cpu_ms | 17.2025 | 1.10012 |
| minstructions | 8.104 | 0.663848 |
| peak_rss_mib | 13.5401 | 13.4993 |
| work_rss_mib | 1.21667 | 0.916667 |
