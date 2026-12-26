---
schema: sanguine-bench/v1
case: MultiOutputClassifier
module: multioutput
features: multioutput.MultiOutputClassifier
workload: 20000 rows, 20 columns, 8 targets, LogisticRegression
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4904
heap_bytes_per_run: 31751160
---

# MultiOutputClassifier

20000 rows, 20 columns, 8 targets, LogisticRegression

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 21.1316 | 21.0759 | 21.297 | 21.0842 | 99.7398 | 597.995 | 83.7934 | 14.1875 | 3.34375 |
| sklearn | 6 | 53.8079 | 53.1268 | 54.3746 | 43.5423 | 80.9695 | 784.284 | 183.49 | 161.094 | 3.04688 |
| sklearn_1t | 6 | 53.8349 | 53.6865 | 54.0075 | 44.7629 | 83.1432 | 782.464 | 187.299 | 161.047 | 3.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.54633 | 2.5476 |
| cpu_ms | 2.06516 | 2.12305 |
| minstructions | 1.31152 | 1.30848 |
| peak_rss_mib | 11.3546 | 11.3513 |
| work_rss_mib | 0.911215 | 0.915888 |
