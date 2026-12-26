---
schema: sanguine-bench/v1
case: permutation_test_score
module: model_selection
features: model_selection.permutation_test_score
workload: 20000 rows, 20 columns, 5 splits, ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 2013
heap_bytes_per_run: 211262504
---

# permutation_test_score

20000 rows, 20 columns, 5 splits, ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 12 | 26.1601 | 26.075 | 26.2072 | 26.0725 | 99.7179 | 586.21 | 93.9862 | 13.7031 | 4.1875 |
| sklearn | 6 | 56.5983 | 56.4353 | 57.2503 | 48.7801 | 86.0039 | 1032.93 | 203.67 | 149.047 | 5.89062 |
| sklearn_1t | 6 | 56.4872 | 56.2312 | 56.9145 | 49.1341 | 86.8515 | 1033.54 | 205.157 | 149.156 | 5.92188 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.16354 | 2.15929 |
| cpu_ms | 1.87095 | 1.88452 |
| minstructions | 1.76204 | 1.76309 |
| peak_rss_mib | 10.8769 | 10.8848 |
| work_rss_mib | 1.40672 | 1.41418 |
