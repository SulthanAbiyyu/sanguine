---
schema: sanguine-bench/v1
case: SelectPercentile
module: feature_selection
features: feature_selection.SelectPercentile
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 42
heap_bytes_per_run: 101000
---

# SelectPercentile

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 460 | 0.656605 | 0.58925 | 0.666417 | 1.36508 | 209.008 | 36.9687 | 4.49527 | 22.9688 | 1.07812 |
| sklearn | 69 | 4.38171 | 4.26112 | 4.51458 | 3.79421 | 86.3684 | 57.1927 | 14.697 | 200.984 | 34.7969 |
| sklearn_1t | 68 | 4.37687 | 4.25358 | 4.68771 | 3.16257 | 71.6994 | 54.739 | 14.3693 | 200.906 | 34.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.67328 | 6.66592 |
| cpu_ms | 2.77948 | 2.31676 |
| minstructions | 1.54706 | 1.48068 |
| peak_rss_mib | 8.75034 | 8.74694 |
| work_rss_mib | 32.2754 | 32.3478 |
