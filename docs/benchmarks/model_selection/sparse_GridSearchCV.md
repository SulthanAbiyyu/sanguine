---
schema: sanguine-bench/v1
case: sparse_GridSearchCV
module: model_selection
features: model_selection.GridSearchCV
workload: 5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 3533
heap_bytes_per_run: 34002936
---

# sparse_GridSearchCV

5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 29.9331 | 29.8748 | 33.2929 | 30.5746 | 99.5016 | 1004.2 | 120.684 | 12.2344 | 2.3125 |
| sklearn | 6 | 58.1316 | 57.1949 | 58.4041 | 56.4876 | 97.349 | 1105.35 | 219.82 | 141.844 | 1.15625 |
| sklearn_1t | 6 | 57.0769 | 56.6694 | 58.1572 | 50.6696 | 88.6391 | 1124.05 | 201.824 | 141.688 | 1.03125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.94205 | 1.90681 |
| cpu_ms | 1.84753 | 1.65724 |
| minstructions | 1.10073 | 1.11935 |
| peak_rss_mib | 11.5939 | 11.5811 |
| work_rss_mib | 0.5 | 0.445946 |
