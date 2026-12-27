---
schema: sanguine-bench/v1
case: given_DictionaryLearning
module: decomposition
features: decomposition.DictionaryLearning
workload: 1000 rows, 64 columns, 20 given words, lasso by descent, 10 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 7.17e-08
max_rel_error: 7.17e-08
heap_allocs_per_run: 7994
heap_bytes_per_run: 8292968
---

# given_DictionaryLearning

1000 rows, 64 columns, 20 given words, lasso by descent, 10 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 170 | 1.76862 | 1.64417 | 1.88442 | 5.98505 | 337.526 | 92.4508 | 20.8515 | 11.5312 | 3.65625 |
| sklearn | 5 | 87.7261 | 87.2409 | 88.3008 | 80.0868 | 91.1664 | 1629.24 | 331.805 | 138.766 | 0.671875 |
| sklearn_1t | 5 | 90.2375 | 89.3416 | 95.5496 | 88.8525 | 97.3267 | 1634.04 | 359.085 | 138.891 | 0.921875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 49.6013 | 51.0213 |
| cpu_ms | 13.3811 | 14.8457 |
| minstructions | 17.6228 | 17.6747 |
| peak_rss_mib | 12.0339 | 12.0447 |
| work_rss_mib | 0.183761 | 0.252137 |
