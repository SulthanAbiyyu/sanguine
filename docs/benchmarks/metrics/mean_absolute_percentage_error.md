---
schema: sanguine-bench/v1
case: mean_absolute_percentage_error
module: metrics
features: metrics.mean_absolute_percentage_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5.55e-16
max_rel_error: 5.55e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_absolute_percentage_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8674 | 0.034458 | 0.03425 | 0.034708 | 0.0346184 | 100.149 | 0.925802 | 0.139874 | 4.03125 | 0.078125 |
| sklearn | 1400 | 0.211958 | 0.205333 | 0.227791 | 0.192148 | 89.7653 | 4.02762 | 0.824097 | 134.984 | 0 |
| sklearn_1t | 1359 | 0.218 | 0.203666 | 0.237667 | 0.244214 | 110.782 | 4.03626 | 0.967854 | 136.406 | 1.21875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.1512 | 6.32654 |
| cpu_ms | 5.55047 | 7.05445 |
| minstructions | 4.35041 | 4.35974 |
| peak_rss_mib | 33.4845 | 33.8372 |
| work_rss_mib | 0 | 15.6 |
