---
schema: sanguine-bench/v1
case: DecisionTreeRegressor
module: tree
features: tree.DecisionTreeRegressor
workload: 20000 rows, 20 columns, at least 5 rows per leaf, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.33e-15
max_rel_error: 1.33e-15
heap_allocs_per_run: 13385
heap_bytes_per_run: 16767404
---

# DecisionTreeRegressor

20000 rows, 20 columns, at least 5 rows per leaf, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.0995 | 18.8514 | 19.2525 | 32.2902 | 169.147 | 580.665 | 118.426 | 23.0156 | 13.1406 |
| sklearn | 5 | 292.591 | 291.561 | 292.987 | 282.813 | 96.7331 | 2462.14 | 1156.06 | 158.984 | 1.70312 |
| sklearn_1t | 5 | 291.981 | 291.457 | 295.317 | 286.553 | 97.9197 | 2481.82 | 1167.63 | 159.016 | 1.89062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 15.3193 | 15.2874 |
| cpu_ms | 8.75848 | 8.87432 |
| minstructions | 4.2402 | 4.2741 |
| peak_rss_mib | 6.90767 | 6.90903 |
| work_rss_mib | 0.129608 | 0.143876 |
