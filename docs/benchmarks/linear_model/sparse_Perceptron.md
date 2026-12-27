---
schema: sanguine-bench/v1
case: sparse_Perceptron
module: linear_model
features: linear_model.Perceptron
workload: 20000 rows, 5000 columns, 50 values a row, 5 classes, 20 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 94
heap_bytes_per_run: 4911752
---

# sparse_Perceptron

20000 rows, 5000 columns, 50 values a row, 5 classes, 20 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 47.0277 | 42.698 | 53.2771 | 191.696 | 406.833 | 1734.5 | 453.502 | 50.5781 | 6.26562 |
| sklearn | 5 | 89.1823 | 88.0324 | 95.9421 | 88.1668 | 96.6857 | 1048.31 | 306.925 | 184.078 | 1.82812 |
| sklearn_1t | 5 | 81.4342 | 79.7324 | 82.279 | 28.1717 | 34.7136 | 1051.58 | 304.751 | 184.094 | 1.96875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.89638 | 1.73162 |
| cpu_ms | 0.45993 | 0.14696 |
| minstructions | 0.604387 | 0.606271 |
| peak_rss_mib | 3.63948 | 3.63979 |
| work_rss_mib | 0.291771 | 0.314214 |
