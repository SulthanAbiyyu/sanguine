---
schema: sanguine-bench/v1
case: sparse_MultiOutputClassifier
module: multioutput
features: multioutput.MultiOutputClassifier
workload: 5000 rows, 1000 columns, 30 values a row, 4 targets, LogisticRegression
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 10533
heap_bytes_per_run: 75767176
---

# sparse_MultiOutputClassifier

5000 rows, 1000 columns, 30 values a row, 4 targets, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 33.5938 | 33.2892 | 35.6984 | 34.0984 | 100.299 | 795.073 | 110.382 | 13.375 | 1.04688 |
| sklearn | 5 | 62.886 | 62.5953 | 63.6105 | 21.852 | 34.7132 | 1103.85 | 199.108 | 146.031 | 1.10938 |
| sklearn_1t | 5 | 61.835 | 61.6091 | 62.0768 | 5.7135 | 9.23874 | 1094.24 | 196.551 | 146.125 | 0.65625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.87195 | 1.84067 |
| cpu_ms | 0.640851 | 0.167559 |
| minstructions | 1.38836 | 1.37627 |
| peak_rss_mib | 10.9182 | 10.9252 |
| work_rss_mib | 1.0597 | 0.626866 |
