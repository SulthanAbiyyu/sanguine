---
schema: sanguine-bench/v1
case: SelectFwe
module: feature_selection
features: feature_selection.SelectFwe
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 41
heap_bytes_per_run: 99856
---

# SelectFwe

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 460 | 0.654958 | 0.594667 | 0.669958 | 1.36839 | 209.538 | 36.9639 | 4.49725 | 22.9375 | 1.0625 |
| sklearn | 69 | 4.33646 | 4.21213 | 4.54775 | 4.08771 | 93.7625 | 57.3537 | 15.7012 | 200.672 | 34.5469 |
| sklearn_1t | 70 | 4.32552 | 4.20908 | 4.46383 | 3.38644 | 77.9752 | 55.5359 | 14.9933 | 200.734 | 34.7188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.62097 | 6.60427 |
| cpu_ms | 2.98724 | 2.47476 |
| minstructions | 1.55162 | 1.50244 |
| peak_rss_mib | 8.74864 | 8.75136 |
| work_rss_mib | 32.5147 | 32.6765 |
