---
schema: sanguine-bench/v1
case: RFECV
module: feature_selection
features: feature_selection.RFECV
workload: 5000 rows, 30 columns, Ridge, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 3.33e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 9650
heap_bytes_per_run: 129846980
---

# RFECV

5000 rows, 30 columns, Ridge, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 20 | 15.5829 | 15.5062 | 15.8042 | 15.6114 | 99.9681 | 337.927 | 57.2839 | 10.7188 | 3.125 |
| sklearn | 5 | 97.1794 | 95.5425 | 100.22 | 95.3597 | 97.7992 | 1335.59 | 375.473 | 153.141 | 1.64062 |
| sklearn_1t | 5 | 95.1905 | 94.0183 | 95.4197 | 132.851 | 139.99 | 1361.99 | 463.824 | 154 | 2.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.23627 | 6.10864 |
| cpu_ms | 6.10834 | 8.50988 |
| minstructions | 3.9523 | 4.03042 |
| peak_rss_mib | 14.2872 | 14.3673 |
| work_rss_mib | 0.525 | 0.84 |
