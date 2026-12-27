---
schema: sanguine-bench/v1
case: sparse_add_dummy_feature
module: preprocessing
features: preprocessing.add_dummy_feature
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 17
heap_bytes_per_run: 41848704
---

# sparse_add_dummy_feature

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 116 | 2.39075 | 2.30858 | 3.73233 | 2.607 | 100.784 | 59.9068 | 10.4896 | 172.812 | 58.6406 |
| sklearn | 16 | 19.4519 | 18.8062 | 21.2422 | 17.4986 | 88.6556 | 191.951 | 72.5065 | 369.578 | 116.875 |
| sklearn_1t | 16 | 19.0516 | 18.2871 | 21.0108 | 17.7782 | 91.8101 | 202.951 | 73.0438 | 369.484 | 116.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.1363 | 7.96886 |
| cpu_ms | 6.71216 | 6.81942 |
| minstructions | 3.20415 | 3.38778 |
| peak_rss_mib | 2.13861 | 2.13807 |
| work_rss_mib | 1.99307 | 1.99307 |
