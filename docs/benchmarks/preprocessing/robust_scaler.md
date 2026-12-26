---
schema: sanguine-bench/v1
case: robust_scaler
module: preprocessing
features: preprocessing.RobustScaler
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 10
heap_bytes_per_run: 3361088
---

# robust_scaler

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 142 | 2.11146 | 2.097 | 2.15371 | 2.12049 | 100.026 | 53.2276 | 8.54931 | 15.5781 | 6.42188 |
| sklearn | 34 | 8.97271 | 8.853 | 9.17775 | 6.86674 | 76.3306 | 49.9957 | 30.3127 | 143.938 | 5.73438 |
| sklearn_1t | 34 | 8.85396 | 8.77025 | 9.09967 | 6.71874 | 75.6755 | 50.3486 | 30.0602 | 144.234 | 5.95312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.24953 | 4.19329 |
| cpu_ms | 3.23828 | 3.16849 |
| minstructions | 0.939282 | 0.945912 |
| peak_rss_mib | 9.23972 | 9.25878 |
| work_rss_mib | 0.892944 | 0.927007 |
