---
schema: sanguine-bench/v1
case: sparse_PoissonRegressor
module: linear_model
features: linear_model.PoissonRegressor
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.39e-05
max_rel_error: 3.01e-06
heap_allocs_per_run: 1513
heap_bytes_per_run: 55129104
---

# sparse_PoissonRegressor

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 24.8013 | 24.6312 | 28.0225 | 25.1305 | 99.4838 | 771.224 | 99.5682 | 46.7188 | 2.4375 |
| sklearn | 10 | 29.8586 | 28.8529 | 34.7167 | 335.284 | 1105.29 | 4819.26 | 1086.35 | 184.688 | 2.75 |
| sklearn_1t | 11 | 28.5186 | 28.4488 | 28.8702 | 25.4963 | 89.2256 | 527.151 | 104.848 | 183.625 | 1.70312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.20391 | 1.14988 |
| cpu_ms | 13.3417 | 1.01456 |
| minstructions | 6.24885 | 0.683526 |
| peak_rss_mib | 3.95318 | 3.93043 |
| work_rss_mib | 1.12821 | 0.698718 |
