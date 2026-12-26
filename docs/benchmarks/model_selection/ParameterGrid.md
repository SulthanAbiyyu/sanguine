---
schema: sanguine-bench/v1
case: ParameterGrid
module: model_selection
features: model_selection.ParameterGrid
workload: 8000 combinations of 3 settings
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 16028
heap_bytes_per_run: 1869176
---

# ParameterGrid

8000 combinations of 3 settings

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 753 | 0.396417 | 0.388875 | 0.414084 | 0.397436 | 99.6946 | 11.4003 | 1.60729 | 7.73438 | 1.64062 |
| sklearn | 145 | 2.06917 | 1.93542 | 2.12754 | 1.66182 | 80.1319 | 53.8881 | 7.27882 | 140.672 | 0 |
| sklearn_1t | 145 | 2.07929 | 2.002 | 2.13696 | 1.75348 | 84.3707 | 53.8578 | 7.44434 | 140.672 | 0.015625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.21967 | 5.24521 |
| cpu_ms | 4.18135 | 4.41198 |
| minstructions | 4.72689 | 4.72423 |
| peak_rss_mib | 18.1879 | 18.1879 |
| work_rss_mib | 0 | 0.00952381 |
