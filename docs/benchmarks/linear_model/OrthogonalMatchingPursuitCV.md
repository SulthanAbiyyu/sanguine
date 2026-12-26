---
schema: sanguine-bench/v1
case: OrthogonalMatchingPursuitCV
module: linear_model
features: linear_model.OrthogonalMatchingPursuitCV
workload: 5000 rows, 50 columns, 5 splits, at most 20 used
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.4e-14
max_rel_error: 5.75e-15
heap_allocs_per_run: 1675
heap_bytes_per_run: 13676980
---

# OrthogonalMatchingPursuitCV

5000 rows, 50 columns, 5 splits, at most 20 used

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 161 | 1.86758 | 1.84921 | 1.89583 | 1.86777 | 99.8506 | 39.3769 | 6.51732 | 10.4844 | 2.1875 |
| sklearn | 54 | 5.63431 | 5.52313 | 5.84237 | 4.5926 | 81.4253 | 76.4038 | 17.8892 | 146.875 | 5.6875 |
| sklearn_1t | 54 | 5.59765 | 5.51542 | 5.82146 | 4.57262 | 81.3453 | 76.1807 | 17.7256 | 146.812 | 5.26562 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.0169 | 2.99727 |
| cpu_ms | 2.45887 | 2.44817 |
| minstructions | 1.94032 | 1.93465 |
| peak_rss_mib | 14.0089 | 14.003 |
| work_rss_mib | 2.6 | 2.40714 |
