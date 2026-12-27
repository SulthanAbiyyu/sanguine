---
schema: sanguine-bench/v1
case: sparse_OneVsOneClassifier
module: multiclass
features: multiclass.OneVsOneClassifier
workload: 5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 29616
heap_bytes_per_run: 126324432
---

# sparse_OneVsOneClassifier

5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 8 | 39.2056 | 39.0467 | 43.0734 | 39.756 | 99.4962 | 1136.09 | 158.182 | 13.4688 | 1.125 |
| sklearn | 5 | 122.24 | 121.394 | 122.837 | 112.288 | 91.8691 | 2019.06 | 421.055 | 146.266 | 1.23438 |
| sklearn_1t | 5 | 124.827 | 123.477 | 129.503 | 115.292 | 91.8874 | 2017.6 | 434.936 | 146.359 | 1.96875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.11793 | 3.1839 |
| cpu_ms | 2.82442 | 2.89999 |
| minstructions | 1.77721 | 1.77592 |
| peak_rss_mib | 10.8596 | 10.8666 |
| work_rss_mib | 1.09722 | 1.75 |
