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
heap_allocs_per_run: 1900
heap_bytes_per_run: 103975804
---

# sparse_MLPClassifier

5000 rows, 2000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 33.1537 | 33.018 | 33.4367 | 33.1954 | 100.063 | 682.056 | 130.899 | 17.6719 | 2.15625 |
| sklearn | 7 | 47.049 | 46.5812 | 47.6074 | 39.147 | 83.2683 | 638.959 | 166.346 | 150.531 | 0.46875 |
| sklearn_1t | 7 | 46.9177 | 46.8572 | 47.4872 | 38.2586 | 81.2014 | 620.03 | 162.43 | 150.516 | 0.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.41912 | 1.41516 |
| cpu_ms | 1.17929 | 1.15253 |
| minstructions | 0.936813 | 0.90906 |
| peak_rss_mib | 8.51813 | 8.51724 |
| work_rss_mib | 0.217391 | 0.173913 |
