---
schema: sanguine-bench/v1
case: mean_squared_error
module: metrics
features: metrics.mean_squared_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.39e-17
max_rel_error: 1.39e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_squared_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.014875 | 0.014791 | 0.014959 | 0.0150201 | 100.586 | 0.575754 | 0.0604281 | 4.375 | 0.09375 |
| sklearn | 1950 | 0.152875 | 0.146417 | 0.159792 | 0.126711 | 82.471 | 2.80903 | 0.545648 | 135.109 | 0.0625 |
| sklearn_1t | 1951 | 0.153167 | 0.145917 | 0.159667 | 0.138744 | 90.3483 | 2.8397 | 0.57628 | 135.188 | 0.078125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.2773 | 10.2969 |
| cpu_ms | 8.43613 | 9.23725 |
| minstructions | 4.87886 | 4.93214 |
| peak_rss_mib | 30.8821 | 30.9 |
| work_rss_mib | 0.666667 | 0.833333 |
