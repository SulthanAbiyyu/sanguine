---
schema: sanguine-bench/v1
case: GaussianMixture
module: mixture
features: mixture.GaussianMixture
workload: 10000 rows, 10 columns, 4 clouds with own covariances, fit and score
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 9.24e-14
max_rel_error: 5.97e-15
heap_allocs_per_run: 10397
heap_bytes_per_run: 19241448
---

# GaussianMixture

10000 rows, 10 columns, 4 clouds with own covariances, fit and score

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 67 | 4.56208 | 4.11192 | 4.78562 | 12.7146 | 279.976 | 184.844 | 41.6136 | 14.8594 | 7.5625 |
| sklearn | 27 | 11.554 | 10.7423 | 12.2017 | 124.231 | 1079.99 | 1715.39 | 402.156 | 144.672 | 6.5625 |
| sklearn_1t | 28 | 10.6013 | 10.364 | 11.3531 | 10.3902 | 96.6165 | 207.801 | 41.9102 | 143.906 | 5.82812 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.53262 | 2.32378 |
| cpu_ms | 9.77069 | 0.817186 |
| minstructions | 9.28022 | 1.1242 |
| peak_rss_mib | 9.73607 | 9.68454 |
| work_rss_mib | 0.867769 | 0.770661 |
