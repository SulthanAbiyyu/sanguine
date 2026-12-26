---
schema: sanguine-bench/v1
case: MultiTaskLassoCV
module: linear_model
features: linear_model.MultiTaskLassoCV
workload: 5000 rows, 20 columns, 3 targets, 5 splits, 100 penalties, tolerance 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 4.6e-11
max_rel_error: 3.18e-11
heap_allocs_per_run: 6941
heap_bytes_per_run: 7604392
---

# MultiTaskLassoCV

5000 rows, 20 columns, 3 targets, 5 splits, 100 penalties, tolerance 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 109 | 2.74863 | 2.71471 | 2.8045 | 2.74484 | 99.6799 | 65.4032 | 10.4749 | 8.51562 | 1.20312 |
| sklearn | 6 | 55.5888 | 55.2501 | 63.4422 | 52.3964 | 92.1616 | 526.46 | 203.732 | 146.875 | 6.5625 |
| sklearn_1t | 6 | 55.5613 | 55.2248 | 56.079 | 48.8474 | 87.8027 | 518.161 | 194.435 | 146.656 | 6.32812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 20.2242 | 20.2142 |
| cpu_ms | 19.0891 | 17.7961 |
| minstructions | 8.04945 | 7.92256 |
| peak_rss_mib | 17.2477 | 17.222 |
| work_rss_mib | 5.45455 | 5.25974 |
