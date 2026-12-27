---
schema: sanguine-bench/v1
case: sparse_MultinomialNB
module: naive_bayes
features: naive_bayes.MultinomialNB
workload: 20000 rows, 5000 columns, 50 values a row, 5 classes
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.13e-13
max_rel_error: 1.13e-13
heap_allocs_per_run: 20013
heap_bytes_per_run: 3644452
---

# sparse_MultinomialNB

20000 rows, 5000 columns, 50 values a row, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 50 | 5.86158 | 5.74763 | 6.76642 | 6.01337 | 99.4775 | 120.676 | 23.6863 | 46.9219 | 2.60938 |
| sklearn | 39 | 7.70921 | 7.58508 | 7.94746 | 6.57552 | 85.1888 | 134.289 | 27.9508 | 187.234 | 5.45312 |
| sklearn_1t | 40 | 7.66335 | 7.53754 | 7.94221 | 6.53893 | 85.2292 | 134.639 | 27.7531 | 187.203 | 5.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.31521 | 1.30739 |
| cpu_ms | 1.09348 | 1.0874 |
| minstructions | 1.1128 | 1.11571 |
| peak_rss_mib | 3.99034 | 3.98968 |
| work_rss_mib | 2.08982 | 2.03593 |
