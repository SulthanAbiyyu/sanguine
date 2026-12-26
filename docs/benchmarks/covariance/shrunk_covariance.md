---
schema: sanguine-bench/v1
case: shrunk_covariance
module: covariance
features: covariance.shrunk_covariance
workload: 1000 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 5e-16
max_rel_error: 5e-16
heap_allocs_per_run: 20
heap_bytes_per_run: 24777368
---

# shrunk_covariance

1000 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 506 | 0.588625 | 0.57225 | 0.611958 | 0.594848 | 100.22 | 10.9914 | 2.40369 | 44.1406 | 30.2969 |
| sklearn | 416 | 0.712542 | 0.688125 | 0.774 | 0.567823 | 78.7119 | 11.1052 | 2.47791 | 188.016 | 30.3438 |
| sklearn_1t | 416 | 0.712916 | 0.6885 | 0.783333 | 0.54359 | 75.2826 | 11.1007 | 2.39715 | 188.047 | 30.6094 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.21052 | 1.21115 |
| cpu_ms | 0.954567 | 0.91383 |
| minstructions | 1.01035 | 1.00995 |
| peak_rss_mib | 4.25947 | 4.26018 |
| work_rss_mib | 1.00155 | 1.01031 |
