---
schema: sanguine-bench/v1
case: sparse_ClassifierChain
module: multioutput
features: multioutput.ClassifierChain
workload: 5000 rows, 1000 columns, 30 values a row, 4 targets, LogisticRegression
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 91801
heap_bytes_per_run: 125058352
---

# sparse_ClassifierChain

5000 rows, 1000 columns, 30 values a row, 4 targets, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 9 | 32.7606 | 32.6721 | 37.38 | 33.3101 | 99.5961 | 917.37 | 132.151 | 16.2344 | 3.89062 |
| sklearn | 5 | 89.6129 | 87.8812 | 92.7558 | 85.6063 | 94.8997 | 1520.86 | 334.406 | 158.844 | 13.5469 |
| sklearn_1t | 5 | 89.5771 | 88.4318 | 91.0855 | 85.4115 | 95.2956 | 1514.7 | 336.682 | 158.766 | 13.4375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.73538 | 2.73429 |
| cpu_ms | 2.56998 | 2.56413 |
| minstructions | 1.65784 | 1.65113 |
| peak_rss_mib | 9.78441 | 9.7796 |
| work_rss_mib | 3.48193 | 3.45382 |
