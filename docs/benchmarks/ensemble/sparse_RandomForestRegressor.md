---
schema: sanguine-bench/v1
case: sparse_RandomForestRegressor
module: ensemble
features: ensemble.RandomForestRegressor
workload: 5000 rows, 2000 columns, 40 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 23094
heap_bytes_per_run: 121889992
---

# sparse_RandomForestRegressor

5000 rows, 2000 columns, 40 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 401.589 | 356.91 | 468.763 | 3529.92 | 879.71 | 39278.2 | 10332.2 | 35.5 | 21.1406 |
| sklearn | 5 | 4769.99 | 4734.29 | 4789.32 | 4779.93 | 100.237 | 44476.4 | 19160.4 | 148.547 | 1.76562 |
| sklearn_1t | 5 | 5401.72 | 5042.36 | 6991.76 | 5503.95 | 94.8081 | 44493.3 | 19585.9 | 149.266 | 2.60938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 11.8778 | 13.4509 |
| cpu_ms | 1.35412 | 1.55923 |
| minstructions | 1.13234 | 1.13277 |
| peak_rss_mib | 4.18442 | 4.20467 |
| work_rss_mib | 0.0835181 | 0.123429 |
