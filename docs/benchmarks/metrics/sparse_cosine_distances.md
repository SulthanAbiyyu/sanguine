---
schema: sanguine-bench/v1
case: sparse_cosine_distances
module: metrics
features: metrics.pairwise.cosine_distances
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_cosine_distances

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 93 | 3.16796 | 2.93846 | 3.63579 | 17.957 | 553.488 | 136.895 | 41.7365 | 80.5938 | 66.2031 |
| sklearn | 31 | 9.77838 | 9.21412 | 10.8938 | 5.72903 | 58.1397 | 94.1963 | 23.7906 | 239.438 | 92.3281 |
| sklearn_1t | 29 | 9.79162 | 9.32896 | 14.5665 | 4.0571 | 38.8162 | 99.0351 | 28.6545 | 244.094 | 96.7656 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.08665 | 3.09083 |
| cpu_ms | 0.319042 | 0.225934 |
| minstructions | 0.688092 | 0.723439 |
| peak_rss_mib | 2.97092 | 3.02869 |
| work_rss_mib | 1.39462 | 1.46165 |
