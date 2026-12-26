---
schema: sanguine-bench/v1
case: BernoulliNB
module: naive_bayes
features: naive_bayes.BernoulliNB
workload: 50000 rows, 20 columns, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 3.44e-15
max_rel_error: 3.44e-15
heap_allocs_per_run: 50050
heap_bytes_per_run: 41160764
---

# BernoulliNB

50000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 83 | 3.60271 | 3.54508 | 3.74533 | 3.62295 | 100.045 | 81.0407 | 14.6538 | 39.2188 | 24.9375 |
| sklearn | 18 | 16.9448 | 16.7195 | 18.6115 | 18.0602 | 104.515 | 224.842 | 72.8698 | 179.219 | 13.6562 |
| sklearn_1t | 18 | 17.5546 | 16.6888 | 18.5373 | 16.3723 | 93.8357 | 223.4 | 68.4862 | 177.781 | 12.2812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.70336 | 4.87262 |
| cpu_ms | 4.98493 | 4.51904 |
| minstructions | 2.77443 | 2.75663 |
| peak_rss_mib | 4.56972 | 4.53307 |
| work_rss_mib | 0.547619 | 0.492481 |
