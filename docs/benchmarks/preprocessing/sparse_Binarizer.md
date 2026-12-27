---
schema: sanguine-bench/v1
case: sparse_Binarizer
module: preprocessing
features: preprocessing.Binarizer
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 3
heap_bytes_per_run: 34595672
---

# sparse_Binarizer

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 88 | 3.34071 | 3.27171 | 3.77596 | 3.38967 | 99.3681 | 85.005 | 13.4322 | 114.219 | 0.078125 |
| sklearn | 15 | 19.9348 | 19.3791 | 21.6818 | 15.6874 | 78.236 | 170.166 | 66.4406 | 255.547 | 4.82812 |
| sklearn_1t | 16 | 19.3379 | 19.1838 | 21.2492 | 14.4321 | 74.1651 | 162.5 | 63.7935 | 255.438 | 4.60938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.96725 | 5.78857 |
| cpu_ms | 4.62799 | 4.25765 |
| minstructions | 2.00183 | 1.91165 |
| peak_rss_mib | 2.23735 | 2.23639 |
| work_rss_mib | 61.8 | 59 |
