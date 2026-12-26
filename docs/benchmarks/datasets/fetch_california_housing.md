---
schema: sanguine-bench/v1
case: fetch_california_housing
module: datasets
features: datasets.fetch_california_housing
workload: 20640 rows, 8 columns, downloaded before; scikit-learn reads its own cache
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 32
heap_bytes_per_run: 12595640
---

# fetch_california_housing

20640 rows, 8 columns, downloaded before; scikit-learn reads its own cache

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 236 | 1.27177 | 1.22917 | 1.30292 | 2.59732 | 203.964 | 44.8272 | 9.51138 | 23.7969 | 17.4531 |
| sklearn | 199 | 1.50617 | 1.44825 | 1.59133 | 1.35316 | 89.3747 | 19.1408 | 5.77131 | 142.859 | 4.09375 |
| sklearn_1t | 198 | 1.50648 | 1.43312 | 1.63 | 1.34236 | 88.2568 | 20.0961 | 5.83076 | 142.766 | 3.96875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.18431 | 1.18455 |
| cpu_ms | 0.520984 | 0.516825 |
| minstructions | 0.42699 | 0.4483 |
| peak_rss_mib | 6.00328 | 5.99934 |
| work_rss_mib | 0.234557 | 0.227395 |
