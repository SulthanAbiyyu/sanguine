---
schema: sanguine-bench/v1
case: mean_squared_log_error
module: metrics
features: metrics.mean_squared_log_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.6e-18
max_rel_error: 2.6e-18
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_squared_log_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 740 | 0.3815 | 0.38025 | 0.452083 | 0.400682 | 98.7929 | 8.55744 | 1.5815 | 5.17188 | 0.09375 |
| sklearn | 261 | 1.1345 | 1.09746 | 1.26983 | 1.28614 | 111.634 | 21.7024 | 4.89611 | 135.766 | 0.296875 |
| sklearn_1t | 266 | 1.12862 | 1.11333 | 1.15179 | 1.13588 | 100.367 | 21.7084 | 4.58874 | 135.281 | 0.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.97379 | 2.95839 |
| cpu_ms | 3.20987 | 2.83487 |
| minstructions | 2.53609 | 2.53678 |
| peak_rss_mib | 26.2508 | 26.1571 |
| work_rss_mib | 3.16667 | 3.66667 |
