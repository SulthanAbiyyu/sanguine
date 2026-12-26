---
schema: sanguine-bench/v1
case: root_mean_squared_error
module: metrics
features: metrics.root_mean_squared_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 6.94e-17
max_rel_error: 6.94e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# root_mean_squared_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.019208 | 0.019125 | 0.029625 | 0.0203168 | 98.5001 | 0.725694 | 0.07661 | 4.03125 | 0.078125 |
| sklearn | 1321 | 0.2245 | 0.21375 | 0.239375 | 0.245914 | 108.362 | 4.4409 | 0.973162 | 135.172 | 0.0625 |
| sklearn_1t | 1286 | 0.229791 | 0.220375 | 0.267792 | 0.22703 | 97.3999 | 4.36357 | 0.906471 | 135.922 | 0.796875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.6878 | 11.9633 |
| cpu_ms | 12.104 | 11.1745 |
| minstructions | 6.11953 | 6.01296 |
| peak_rss_mib | 33.531 | 33.7171 |
| work_rss_mib | 0.8 | 10.2 |
