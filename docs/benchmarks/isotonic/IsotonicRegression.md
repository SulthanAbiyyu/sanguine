---
schema: sanguine-bench/v1
case: IsotonicRegression
module: isotonic
features: isotonic.IsotonicRegression
workload: 100000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-15
max_rel_error: 1.09e-15
heap_allocs_per_run: 120
heap_bytes_per_run: 18298496
---

# IsotonicRegression

100000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 75 | 3.9605 | 3.76379 | 4.2615 | 3.99957 | 99.9048 | 54.6955 | 16.1425 | 14.8281 | 6.29688 |
| sklearn | 23 | 13.0515 | 12.8651 | 13.2943 | 9.04375 | 69.2555 | 83.1406 | 42.3201 | 145.094 | 5.42188 |
| sklearn_1t | 23 | 13.0729 | 12.8376 | 13.2431 | 8.79833 | 67.4017 | 80.691 | 41.257 | 144.938 | 5.65625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.29541 | 3.30081 |
| cpu_ms | 2.26118 | 2.19982 |
| minstructions | 1.52006 | 1.47528 |
| peak_rss_mib | 9.78504 | 9.7745 |
| work_rss_mib | 0.861042 | 0.898263 |
