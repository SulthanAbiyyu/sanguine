---
schema: sanguine-bench/v1
case: GammaRegressor
module: linear_model
features: linear_model.GammaRegressor
workload: 20000 rows, 20 columns, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 4.09e-09
max_rel_error: 4.09e-09
heap_allocs_per_run: 344
heap_bytes_per_run: 1228256
---

# GammaRegressor

20000 rows, 20 columns, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 230 | 1.26385 | 1.24471 | 1.49354 | 1.29359 | 98.7599 | 33.2505 | 5.11593 | 11.0625 | 1.29688 |
| sklearn | 204 | 1.28494 | 1.23367 | 2.36921 | 16.1316 | 1094.99 | 219.328 | 51.8535 | 144.844 | 0.765625 |
| sklearn_1t | 210 | 1.40525 | 1.37721 | 1.58638 | 1.2033 | 84.0508 | 19.6831 | 4.94372 | 144.422 | 0.734375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.01668 | 1.11188 |
| cpu_ms | 12.4704 | 0.930199 |
| minstructions | 6.59621 | 0.591965 |
| peak_rss_mib | 13.0932 | 13.0551 |
| work_rss_mib | 0.590361 | 0.566265 |
