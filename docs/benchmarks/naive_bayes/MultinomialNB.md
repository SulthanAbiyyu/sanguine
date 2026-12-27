---
schema: sanguine-bench/v1
case: MultinomialNB
module: naive_bayes
features: naive_bayes.MultinomialNB
workload: 50000 rows, 20 columns, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 6.88e-15
max_rel_error: 6.88e-15
heap_allocs_per_run: 50012
heap_bytes_per_run: 7606044
---

# MultinomialNB

50000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 102 | 2.88138 | 2.84517 | 3.3165 | 2.95115 | 100.293 | 65.0098 | 11.6606 | 25.875 | 11.3125 |
| sklearn | 48 | 6.23248 | 6.14892 | 6.48975 | 5.2731 | 84.2407 | 125.35 | 22.3365 | 171.391 | 12.6094 |
| sklearn_1t | 48 | 6.25619 | 6.15546 | 6.44708 | 5.34608 | 85.1836 | 125.677 | 22.7323 | 171.297 | 12.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.16302 | 2.17125 |
| cpu_ms | 1.7868 | 1.81153 |
| minstructions | 1.92817 | 1.9332 |
| peak_rss_mib | 6.62379 | 6.62017 |
| work_rss_mib | 1.11464 | 1.08702 |
