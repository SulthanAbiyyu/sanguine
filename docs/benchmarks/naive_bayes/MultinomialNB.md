---
schema: sanguine-bench/v1
case: MultinomialNB
module: naive_bayes
features: naive_bayes.MultinomialNB
workload: 50000 rows, 20 columns, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 6.88e-15
max_rel_error: 6.88e-15
heap_allocs_per_run: 50013
heap_bytes_per_run: 7606212
---

# MultinomialNB

50000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 106 | 2.82221 | 2.78021 | 3.00533 | 2.86479 | 100.155 | 64.4857 | 11.466 | 27.3906 | 13.0938 |
| sklearn | 48 | 6.28594 | 6.17675 | 6.49137 | 5.1361 | 81.3781 | 125.546 | 22.1854 | 177.516 | 11.9531 |
| sklearn_1t | 49 | 6.21979 | 6.12333 | 6.41829 | 4.75962 | 76.1813 | 127.701 | 20.9229 | 177.453 | 11.6094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.22731 | 2.20387 |
| cpu_ms | 1.79283 | 1.66142 |
| minstructions | 1.94688 | 1.98029 |
| peak_rss_mib | 6.48089 | 6.47861 |
| work_rss_mib | 0.912888 | 0.886635 |
