---
schema: sanguine-bench/v1
case: sparse_AdaBoostRegressor
module: ensemble
features: ensemble.AdaBoostRegressor
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 11234
heap_bytes_per_run: 49871184
---

# sparse_AdaBoostRegressor

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 36 | 8.15865 | 8.07604 | 9.31029 | 33.7046 | 404.199 | 424.256 | 112.106 | 25.3281 | 10.9844 |
| sklearn | 9 | 36.1254 | 35.8286 | 36.6965 | 30.4777 | 84.3012 | 342 | 128.939 | 147.484 | 0.609375 |
| sklearn_1t | 9 | 36.0216 | 35.6439 | 36.8194 | 30.9663 | 85.8683 | 339.815 | 129.652 | 147.594 | 0.578125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.42786 | 4.41515 |
| cpu_ms | 0.904258 | 0.918755 |
| minstructions | 0.806117 | 0.800966 |
| peak_rss_mib | 5.82295 | 5.82727 |
| work_rss_mib | 0.0554765 | 0.0526316 |
