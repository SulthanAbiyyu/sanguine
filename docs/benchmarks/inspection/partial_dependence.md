---
schema: sanguine-bench/v1
case: partial_dependence
module: inspection
features: inspection.partial_dependence
workload: A tree with 6 levels, 5000 rows, 20 columns
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.58e-16
max_rel_error: 4.58e-16
heap_allocs_per_run: 373
heap_bytes_per_run: 68913992
---

# partial_dependence

A tree with 6 levels, 5000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 19 | 16.129 | 15.461 | 16.2892 | 33.2198 | 207.11 | 655.449 | 118.183 | 44.9844 | 34.0938 |
| sklearn | 7 | 43.7319 | 43.3738 | 44.4832 | 36.5489 | 83.3599 | 834.749 | 158.337 | 189.797 | 35.1406 |
| sklearn_1t | 7 | 43.475 | 42.7991 | 44.421 | 35.9404 | 82.7477 | 829.998 | 155.878 | 189.719 | 35.0312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.71138 | 2.69545 |
| cpu_ms | 1.10021 | 1.0819 |
| minstructions | 1.27355 | 1.26631 |
| peak_rss_mib | 4.21917 | 4.21744 |
| work_rss_mib | 1.03071 | 1.0275 |
