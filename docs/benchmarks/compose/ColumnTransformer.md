---
schema: sanguine-bench/v1
case: ColumnTransformer
module: compose
features: compose.ColumnTransformer
workload: 50000 rows, 10 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.11e-15
max_rel_error: 1.44e-15
heap_allocs_per_run: 31
heap_bytes_per_run: 13601234
---

# ColumnTransformer

50000 rows, 10 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 248 | 1.20823 | 1.19604 | 1.23175 | 1.20914 | 99.8404 | 39.3403 | 4.89036 | 22.125 | 12.1719 |
| sklearn | 210 | 1.41073 | 1.37958 | 1.50737 | 1.21055 | 84.7467 | 22.6258 | 5.17591 | 158.625 | 15.5469 |
| sklearn_1t | 208 | 1.41642 | 1.37854 | 1.60754 | 1.162 | 80.4844 | 22.5453 | 5.0723 | 158.719 | 15.4844 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.1676 | 1.17231 |
| cpu_ms | 1.00116 | 0.961012 |
| minstructions | 0.575132 | 0.573086 |
| peak_rss_mib | 7.16949 | 7.17373 |
| work_rss_mib | 1.27728 | 1.27214 |
