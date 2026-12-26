---
schema: sanguine-bench/v1
case: PredefinedSplit
module: model_selection
features: model_selection.PredefinedSplit
workload: 200000 rows, 4 parts
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 96
heap_bytes_per_run: 17336224
---

# PredefinedSplit

200000 rows, 4 parts

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 168 | 1.77433 | 1.74113 | 1.89825 | 1.78871 | 99.6134 | 40.5018 | 7.18361 | 18.8594 | 3.39062 |
| sklearn | 66 | 4.55831 | 4.51854 | 4.78529 | 3.98772 | 86.9044 | 60.9822 | 16.8352 | 145.219 | 3.53125 |
| sklearn_1t | 66 | 4.57717 | 4.52483 | 4.74075 | 3.65903 | 79.3334 | 59.1244 | 15.891 | 145.406 | 3.82812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.56903 | 2.57965 |
| cpu_ms | 2.22938 | 2.04562 |
| minstructions | 1.50567 | 1.4598 |
| peak_rss_mib | 7.70008 | 7.71002 |
| work_rss_mib | 1.04147 | 1.12903 |
