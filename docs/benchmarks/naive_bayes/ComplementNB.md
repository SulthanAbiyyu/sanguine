---
schema: sanguine-bench/v1
case: ComplementNB
module: naive_bayes
features: naive_bayes.ComplementNB
workload: 50000 rows, 20 columns, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 8.99e-15
max_rel_error: 8.99e-15
heap_allocs_per_run: 50054
heap_bytes_per_run: 7611724
---

# ComplementNB

50000 rows, 20 columns, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 107 | 2.78592 | 2.76554 | 2.84975 | 2.80037 | 99.8147 | 64.6049 | 11.299 | 25.4531 | 11.1406 |
| sklearn | 49 | 6.10121 | 6.05892 | 6.32921 | 5.02386 | 81.7847 | 123.909 | 21.9118 | 177.234 | 11.5 |
| sklearn_1t | 50 | 6.06981 | 6.01371 | 6.26996 | 4.85986 | 79.7381 | 121.892 | 21.2158 | 177.172 | 11.5469 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.19002 | 2.17875 |
| cpu_ms | 1.794 | 1.73544 |
| minstructions | 1.91796 | 1.88673 |
| peak_rss_mib | 6.96317 | 6.96071 |
| work_rss_mib | 1.03226 | 1.03647 |
