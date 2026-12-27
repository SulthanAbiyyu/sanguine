---
schema: sanguine-bench/v1
case: sparse_OneVsRestClassifier
module: multiclass
features: multiclass.OneVsRestClassifier
workload: 5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 14091
heap_bytes_per_run: 92729432
---

# sparse_OneVsRestClassifier

5000 rows, 1000 columns, 30 values a row, 4 classes, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 35.0035 | 34.839 | 38.9163 | 35.7119 | 99.5219 | 1014.18 | 141.993 | 13.5 | 1.17188 |
| sklearn | 5 | 90.6403 | 90.2291 | 93.8865 | 81.2672 | 89.1159 | 1630.67 | 315.368 | 146.078 | 1.29688 |
| sklearn_1t | 5 | 90.6674 | 90.05 | 91.3466 | 82.2907 | 90.6741 | 1630.19 | 318.656 | 146.047 | 1.23438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.58946 | 2.59024 |
| cpu_ms | 2.27563 | 2.30429 |
| minstructions | 1.60787 | 1.60739 |
| peak_rss_mib | 10.8206 | 10.8183 |
| work_rss_mib | 1.10667 | 1.05333 |
