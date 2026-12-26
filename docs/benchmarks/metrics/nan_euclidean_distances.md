---
schema: sanguine-bench/v1
case: nan_euclidean_distances
module: metrics
features: metrics.pairwise.nan_euclidean_distances
workload: 1000 by 1000 rows, 20 columns, 1 in 7 missing
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.78e-15
max_rel_error: 3.76e-16
heap_allocs_per_run: 3
heap_bytes_per_run: 16161304
---

# nan_euclidean_distances

1000 by 1000 rows, 20 columns, 1 in 7 missing

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 48 | 6.3021 | 6.26638 | 6.4585 | 6.31969 | 99.956 | 113.634 | 25.5624 | 25.25 | 23.2656 |
| sklearn | 76 | 3.39608 | 3.28558 | 6.42788 | 3.90503 | 88.2052 | 55.9765 | 15.4048 | 158.359 | 24.5625 |
| sklearn_1t | 77 | 3.36338 | 3.272 | 9.35587 | 5.29236 | 133.544 | 56.7905 | 18.658 | 159.281 | 25.6094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.538881 | 0.533691 |
| cpu_ms | 0.617914 | 0.837439 |
| minstructions | 0.492605 | 0.499768 |
| peak_rss_mib | 6.27166 | 6.30817 |
| work_rss_mib | 1.05574 | 1.10074 |
