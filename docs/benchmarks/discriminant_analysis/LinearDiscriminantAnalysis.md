---
schema: sanguine-bench/v1
case: LinearDiscriminantAnalysis
module: discriminant_analysis
features: discriminant_analysis.LinearDiscriminantAnalysis
workload: 20000 rows, 40 columns, 5 classes, fit and chances
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 2.37e-20
max_rel_error: 2.37e-20
heap_allocs_per_run: 20362
heap_bytes_per_run: 9953148
---

# LinearDiscriminantAnalysis

20000 rows, 40 columns, 5 classes, fit and chances

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 194 | 1.55608 | 1.42338 | 1.61783 | 1.96636 | 126.787 | 36.3489 | 7.13668 | 22.3125 | 9.73438 |
| sklearn | 20 | 15.2041 | 14.2552 | 15.8353 | 26.4925 | 174.811 | 305.987 | 90.589 | 194.062 | 31.7656 |
| sklearn_1t | 19 | 15.9025 | 15.7718 | 16.722 | 12.6366 | 79.0907 | 272.563 | 54.2905 | 193.25 | 31.0781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 9.77078 | 10.2196 |
| cpu_ms | 13.4729 | 6.4264 |
| minstructions | 8.41803 | 7.49851 |
| peak_rss_mib | 8.69748 | 8.66106 |
| work_rss_mib | 3.26324 | 3.19262 |
