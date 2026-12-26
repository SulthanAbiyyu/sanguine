---
schema: sanguine-bench/v1
case: CategoricalNB
module: naive_bayes
features: naive_bayes.CategoricalNB
workload: 50000 rows, 20 columns, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.78e-15
max_rel_error: 1.78e-15
heap_allocs_per_run: 50138
heap_bytes_per_run: 7637460
---

# CategoricalNB

50000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 41 | 7.40092 | 7.33458 | 7.58433 | 7.40443 | 99.8808 | 178.65 | 29.9258 | 20.3438 | 6.03125 |
| sklearn | 16 | 19.2786 | 19.1045 | 20.0322 | 16.4919 | 85.1199 | 426.4 | 69.8957 | 177.453 | 11.875 |
| sklearn_1t | 16 | 19.5986 | 19.3811 | 20.2124 | 15.8642 | 80.6576 | 423.7 | 69.0719 | 177.453 | 11.9375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.6049 | 2.64813 |
| cpu_ms | 2.2273 | 2.14253 |
| minstructions | 2.38679 | 2.37168 |
| peak_rss_mib | 8.72273 | 8.72273 |
| work_rss_mib | 1.96891 | 1.97927 |
