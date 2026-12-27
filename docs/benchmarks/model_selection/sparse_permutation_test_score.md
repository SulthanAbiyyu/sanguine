---
schema: sanguine-bench/v1
case: sparse_permutation_test_score
module: model_selection
features: model_selection.permutation_test_score
workload: 5000 rows, 500 columns, 20 values a row, Ridge, 5 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.39e-16
max_rel_error: 1.39e-16
heap_allocs_per_run: 8012
heap_bytes_per_run: 101502840
---

# sparse_permutation_test_score

5000 rows, 500 columns, 20 values a row, Ridge, 5 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 59.6649 | 59.6105 | 62.8204 | 60.5088 | 99.4112 | 1983.93 | 240.429 | 12.1406 | 2.28125 |
| sklearn | 5 | 111.045 | 110.16 | 115.092 | 106.026 | 94.5549 | 2141.72 | 413.754 | 141.828 | 1.15625 |
| sklearn_1t | 5 | 110.995 | 110.022 | 113.153 | 105.537 | 94.7681 | 2147.96 | 412.749 | 141.75 | 1.14062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.86114 | 1.86031 |
| cpu_ms | 1.75225 | 1.74416 |
| minstructions | 1.07953 | 1.08268 |
| peak_rss_mib | 11.6821 | 11.6757 |
| work_rss_mib | 0.506849 | 0.5 |
