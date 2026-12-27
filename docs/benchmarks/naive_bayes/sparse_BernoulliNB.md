---
schema: sanguine-bench/v1
case: sparse_BernoulliNB
module: naive_bayes
features: naive_bayes.BernoulliNB
workload: 20000 rows, 5000 columns, 50 values a row, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 7.31e-14
max_rel_error: 7.31e-14
heap_allocs_per_run: 20055
heap_bytes_per_run: 53519220
---

# sparse_BernoulliNB

20000 rows, 5000 columns, 50 values a row, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 42 | 7.16002 | 6.99833 | 8.03967 | 7.27605 | 100.118 | 147.97 | 28.7925 | 55.3594 | 11.0469 |
| sklearn | 29 | 10.4451 | 10.3122 | 10.7126 | 9.26343 | 88.6144 | 207.249 | 39.0213 | 187.188 | 5.26562 |
| sklearn_1t | 29 | 10.4516 | 10.3055 | 10.7144 | 10.0401 | 95.9648 | 206.858 | 41.1332 | 187.234 | 5.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.45881 | 1.45971 |
| cpu_ms | 1.27314 | 1.37989 |
| minstructions | 1.40061 | 1.39797 |
| peak_rss_mib | 3.38132 | 3.38216 |
| work_rss_mib | 0.476662 | 0.478076 |
