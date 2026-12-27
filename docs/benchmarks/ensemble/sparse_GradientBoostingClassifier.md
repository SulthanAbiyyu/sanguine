---
schema: sanguine-bench/v1
case: sparse_GradientBoostingClassifier
module: ensemble
features: ensemble.GradientBoostingClassifier
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 5.55e-17
max_rel_error: 5.55e-17
heap_allocs_per_run: 9113
heap_bytes_per_run: 43052793
---

# sparse_GradientBoostingClassifier

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 39.3794 | 38.5048 | 44.2131 | 320.616 | 798.701 | 3984.69 | 1051.51 | 28.9531 | 14.5781 |
| sklearn | 5 | 550.988 | 550.553 | 557.811 | 548.884 | 99.3673 | 4872.22 | 2221.74 | 149.125 | 2.3125 |
| sklearn_1t | 5 | 550.709 | 548.762 | 558.923 | 544.978 | 98.7066 | 4877.9 | 2209.18 | 149.078 | 2.40625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 13.9918 | 13.9847 |
| cpu_ms | 1.71197 | 1.69979 |
| minstructions | 1.22274 | 1.22416 |
| peak_rss_mib | 5.15057 | 5.14895 |
| work_rss_mib | 0.158628 | 0.165059 |
