---
schema: sanguine-bench/v1
case: sparse_MLPClassifier
module: neural_network
features: neural_network.MLPClassifier
workload: 5000 rows, 2000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 1901
heap_bytes_per_run: 103975876
---

# sparse_MLPClassifier

5000 rows, 2000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 38.6839 | 36.8189 | 39.7552 | 38.3756 | 100.015 | 684.405 | 131.836 | 17.7031 | 2.20312 |
| sklearn | 7 | 46.9273 | 46.7522 | 47.9071 | 20.3499 | 43.2385 | 623.311 | 170.968 | 149.141 | 0.203125 |
| sklearn_1t | 7 | 47.0677 | 46.4753 | 47.698 | 17.3736 | 36.8521 | 606.722 | 171.086 | 149.281 | 0.484375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.2131 | 1.21673 |
| cpu_ms | 0.530282 | 0.452726 |
| minstructions | 0.910735 | 0.886495 |
| peak_rss_mib | 8.42454 | 8.43248 |
| work_rss_mib | 0.0921986 | 0.219858 |
