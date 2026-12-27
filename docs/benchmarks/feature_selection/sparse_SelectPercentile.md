---
schema: sanguine-bench/v1
case: sparse_SelectPercentile
module: feature_selection
features: feature_selection.SelectPercentile
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 88
heap_bytes_per_run: 46203516
---

# sparse_SelectPercentile

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 68 | 4.43394 | 4.18196 | 4.5945 | 7.31446 | 165.104 | 116.816 | 24.7728 | 123.344 | 9.1875 |
| sklearn | 13 | 23.6202 | 23.4021 | 24.5517 | 22.1674 | 93.518 | 312.387 | 84.6894 | 264.094 | 13.5781 |
| sklearn_1t | 13 | 23.1356 | 22.9641 | 23.4882 | 18.4713 | 79.6962 | 302.011 | 83.6037 | 263.922 | 13.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.32715 | 5.21784 |
| cpu_ms | 3.03063 | 2.52531 |
| minstructions | 2.67419 | 2.58537 |
| peak_rss_mib | 2.14112 | 2.13973 |
| work_rss_mib | 1.47789 | 1.44218 |
