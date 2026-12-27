---
schema: sanguine-bench/v1
case: sparse_mutual_info_regression
module: feature_selection
features: feature_selection.mutual_info_regression
workload: 2000 rows, 100 columns, 10 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 5e-05
max_abs_error: 1.26e-05
max_rel_error: 1.26e-05
heap_allocs_per_run: 971
heap_bytes_per_run: 5814892
---

# sparse_mutual_info_regression

2000 rows, 100 columns, 10 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 69 | 4.13342 | 3.94942 | 5.44388 | 33.7854 | 771.456 | 255.213 | 112.281 | 12.3594 | 5.10938 |
| sklearn | 5 | 603.726 | 429.17 | 626.327 | 5235.96 | 934.293 | 56175.1 | 12718.7 | 138.453 | 1.98438 |
| sklearn_1t | 5 | 257.648 | 256.001 | 259.758 | 289.4 | 112.331 | 4342.76 | 1024.8 | 137.438 | 1.09375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 146.06 | 62.333 |
| cpu_ms | 154.977 | 8.56585 |
| minstructions | 220.111 | 17.0162 |
| peak_rss_mib | 11.2023 | 11.1201 |
| work_rss_mib | 0.388379 | 0.214067 |
