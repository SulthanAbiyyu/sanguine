---
schema: sanguine-bench/v1
case: SelectFdr
module: feature_selection
features: feature_selection.SelectFdr
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 58
heap_bytes_per_run: 105480
---

# SelectFdr

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 459 | 0.655959 | 0.60175 | 0.669375 | 1.37171 | 209.805 | 37.0052 | 4.50954 | 23.0312 | 1.15625 |
| sklearn | 69 | 4.34563 | 4.23025 | 4.60358 | 3.9257 | 89.7612 | 54.9778 | 15.3041 | 200.719 | 34.1562 |
| sklearn_1t | 68 | 4.38667 | 4.22063 | 4.80725 | 3.49967 | 78.7193 | 54.9702 | 15.3448 | 200.781 | 34.4062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.62484 | 6.68741 |
| cpu_ms | 2.86191 | 2.55132 |
| minstructions | 1.48568 | 1.48547 |
| peak_rss_mib | 8.71506 | 8.71777 |
| work_rss_mib | 29.5405 | 29.7568 |
