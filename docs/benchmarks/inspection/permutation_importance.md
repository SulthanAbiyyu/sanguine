---
schema: sanguine-bench/v1
case: permutation_importance
module: inspection
features: inspection.permutation_importance
workload: A tree with 6 levels, 5000 rows, 20 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.22e-16
max_rel_error: 1.65e-16
heap_allocs_per_run: 912
heap_bytes_per_run: 16543256
---

# permutation_importance

A tree with 6 levels, 5000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 51 | 5.93017 | 5.82175 | 6.03246 | 10.8824 | 183.188 | 196.68 | 37.5001 | 11.5625 | 0.75 |
| sklearn | 12 | 25.122 | 24.7102 | 25.9554 | 22.5738 | 89.6013 | 423.833 | 95.5717 | 154.766 | 0.015625 |
| sklearn_1t | 12 | 25.0943 | 24.8061 | 26.2173 | 20.2996 | 80.116 | 422.29 | 89.8236 | 154.562 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.2363 | 4.23163 |
| cpu_ms | 2.07434 | 1.86536 |
| minstructions | 2.15494 | 2.14709 |
| peak_rss_mib | 13.3851 | 13.3676 |
| work_rss_mib | 0.0208333 | 0 |
