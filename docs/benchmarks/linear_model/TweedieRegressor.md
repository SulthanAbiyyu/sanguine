---
schema: sanguine-bench/v1
case: TweedieRegressor
module: linear_model
features: linear_model.TweedieRegressor
workload: 20000 rows, 20 columns, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.7e-09
max_rel_error: 3.7e-09
heap_allocs_per_run: 344
heap_bytes_per_run: 1228256
---

# TweedieRegressor

20000 rows, 20 columns, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 181 | 1.301 | 1.28804 | 2.60767 | 1.46353 | 87.8985 | 35.5194 | 5.59421 | 11.5938 | 1.8125 |
| sklearn | 169 | 1.51487 | 1.35967 | 2.77758 | 19.3176 | 1086.93 | 250.756 | 62.661 | 144.859 | 1.375 |
| sklearn_1t | 145 | 2.06296 | 2.0135 | 2.14758 | 1.95319 | 94.24 | 29.9122 | 8.02726 | 144.359 | 0.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.16439 | 1.58567 |
| cpu_ms | 13.1993 | 1.33457 |
| minstructions | 7.05968 | 0.842138 |
| peak_rss_mib | 12.4946 | 12.4515 |
| work_rss_mib | 0.758621 | 0.517241 |
