---
schema: sanguine-bench/v1
case: sparse_StackingClassifier
module: ensemble
features: ensemble.StackingClassifier
workload: 5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6, 5 splits
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 6995
heap_bytes_per_run: 177016664
---

# sparse_StackingClassifier

5000 rows, 2000 columns, 40 values a row, trees of depth 3 and 6, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 32.1353 | 31.984 | 37.6681 | 167.386 | 508.346 | 2066.3 | 550.111 | 30.0156 | 15.4844 |
| sklearn | 5 | 176.112 | 175.553 | 194.227 | 171.997 | 95.6583 | 1635.8 | 699.906 | 149.5 | 1.79688 |
| sklearn_1t | 5 | 176.92 | 176.684 | 178.008 | 172.157 | 97.1402 | 1657.25 | 704.461 | 149.578 | 1.90625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.48032 | 5.50548 |
| cpu_ms | 1.02755 | 1.0285 |
| minstructions | 0.791654 | 0.802038 |
| peak_rss_mib | 4.98074 | 4.98334 |
| work_rss_mib | 0.116044 | 0.123108 |
