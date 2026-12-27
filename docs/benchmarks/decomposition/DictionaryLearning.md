---
schema: sanguine-bench/v1
case: DictionaryLearning
module: decomposition
features: decomposition.DictionaryLearning
workload: 1000 rows, 64 columns, 20 words, 10 rounds
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.1e-14
max_rel_error: 1.1e-14
heap_allocs_per_run: 70631
heap_bytes_per_run: 31854344
---

# DictionaryLearning

1000 rows, 64 columns, 20 words, 10 rounds

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 26 | 11.5981 | 11.4258 | 11.8891 | 75.2122 | 630.041 | 874.672 | 250.677 | 13.875 | 6 |
| sklearn | 5 | 2289.76 | 2264.48 | 2597 | 2303.85 | 97.8282 | 39994.1 | 9250.62 | 140.156 | 2.26562 |
| sklearn_1t | 5 | 2331.13 | 2294.04 | 2584.91 | 2331.68 | 97.9092 | 40011.3 | 9350.6 | 140.094 | 1.98438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 197.426 | 200.993 |
| cpu_ms | 30.6313 | 31.0014 |
| minstructions | 45.7247 | 45.7444 |
| peak_rss_mib | 10.1014 | 10.0968 |
| work_rss_mib | 0.377604 | 0.330729 |
