---
schema: sanguine-bench/v1
case: HalvingRandomSearchCV
module: model_selection
features: model_selection.HalvingRandomSearchCV
workload: 20000 rows, 20 columns, 5 splits, ridge with 9 settings
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 2486
heap_bytes_per_run: 41115048
---

# HalvingRandomSearchCV

20000 rows, 20 columns, 5 splits, ridge with 9 settings

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 39 | 7.76262 | 7.68475 | 7.9425 | 7.76277 | 99.8725 | 182.133 | 28.0789 | 14.2344 | 4.65625 |
| sklearn | 6 | 54.9701 | 53.8649 | 56.3068 | 45.785 | 83.1504 | 836.136 | 193.166 | 152.25 | 8.71875 |
| sklearn_1t | 6 | 57.4987 | 54.5855 | 62.2643 | 50.8759 | 87.5843 | 821.534 | 206.484 | 152.328 | 8.79688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.08138 | 7.40712 |
| cpu_ms | 5.89802 | 6.55382 |
| minstructions | 4.59079 | 4.51062 |
| peak_rss_mib | 10.6959 | 10.7014 |
| work_rss_mib | 1.87248 | 1.88926 |
