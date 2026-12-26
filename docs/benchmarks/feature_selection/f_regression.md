---
schema: sanguine-bench/v1
case: f_regression
module: feature_selection
features: feature_selection.f_regression
workload: 20000 rows, 100 columns, 4 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-07
max_abs_error: 1.21e-11
max_rel_error: 1.21e-11
heap_allocs_per_run: 43
heap_bytes_per_run: 540056
---

# f_regression

20000 rows, 100 columns, 4 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 531 | 0.5655 | 0.509834 | 0.592333 | 1.08836 | 192.459 | 26.2655 | 3.60466 | 22.8438 | 0.921875 |
| sklearn | 248 | 1.20069 | 1.17554 | 1.29646 | 1.0171 | 83.7815 | 22.0631 | 3.96691 | 164.859 | 0 |
| sklearn_1t | 248 | 1.1999 | 1.17521 | 1.26842 | 0.870771 | 71.9275 | 22.7095 | 3.94516 | 165.219 | 0.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.12323 | 2.12183 |
| cpu_ms | 0.934518 | 0.800073 |
| minstructions | 0.840005 | 0.864614 |
| peak_rss_mib | 7.21683 | 7.23256 |
| work_rss_mib | 0 | 0.0677966 |
