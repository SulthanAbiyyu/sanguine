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
| sanguine | 10000 | 0.014875 | 0.014791 | 0.014958 | 0.0149887 | 100.185 | 0.57582 | 0.0604122 | 4.03125 | 0.078125 |
| sklearn | 1963 | 0.15225 | 0.145292 | 0.157834 | 0.126488 | 82.9023 | 2.81839 | 0.548891 | 135.719 | 0.578125 |
| sklearn_1t | 1996 | 0.14773 | 0.142 | 0.158875 | 0.158214 | 105.408 | 2.86505 | 0.619242 | 136.094 | 1.07812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.2353 | 9.93139 |
| cpu_ms | 8.43891 | 10.5555 |
| minstructions | 4.89457 | 4.97559 |
| peak_rss_mib | 33.6667 | 33.7597 |
| work_rss_mib | 7.4 | 13.8 |
