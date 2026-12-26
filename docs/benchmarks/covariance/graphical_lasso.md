---
schema: sanguine-bench/v1
case: graphical_lasso
module: covariance
features: covariance.graphical_lasso
workload: covariance of 100 columns in a chain, alpha 0.05, gap below 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.51e-11
max_rel_error: 3.51e-11
heap_allocs_per_run: 3027
heap_bytes_per_run: 3692400
---

# graphical_lasso

covariance of 100 columns in a chain, alpha 0.05, gap below 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 38 | 7.95248 | 7.92542 | 8.39537 | 8.07328 | 99.8321 | 206.395 | 32.5684 | 7.60938 | 0.21875 |
| sklearn | 7 | 43.2014 | 42.9082 | 43.8611 | 36.3091 | 83.9258 | 626.126 | 125.829 | 151.281 | 0.171875 |
| sklearn_1t | 7 | 43.3997 | 43.0002 | 43.6435 | 36.014 | 83.0657 | 636.471 | 126.699 | 151.078 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.43245 | 5.45738 |
| cpu_ms | 4.49744 | 4.46089 |
| minstructions | 3.03363 | 3.08376 |
| peak_rss_mib | 19.8809 | 19.8542 |
| work_rss_mib | 0.785714 | 0 |
