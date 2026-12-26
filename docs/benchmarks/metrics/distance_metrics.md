---
schema: sanguine-bench/v1
case: distance_metrics
module: metrics
features: metrics.pairwise.distance_metrics
workload: Five metrics looked up by name, 300 by 300 rows, 2 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 1.16e-10
max_rel_error: 9.68e-16
heap_allocs_per_run: 21
heap_bytes_per_run: 4374816
---

# distance_metrics

Five metrics looked up by name, 300 by 300 rows, 2 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 254 | 1.17821 | 1.16896 | 1.20967 | 1.17885 | 99.6615 | 17.3262 | 4.76142 | 3.28125 | 1.5625 |
| sklearn | 105 | 2.85487 | 2.81237 | 2.94758 | 2.05723 | 71.6197 | 45.4121 | 9.29633 | 134.062 | 0 |
| sklearn_1t | 106 | 2.84444 | 2.78879 | 2.90696 | 1.75921 | 61.6401 | 44.7849 | 8.27749 | 133.969 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.42307 | 2.41421 |
| cpu_ms | 1.74511 | 1.4923 |
| minstructions | 2.62101 | 2.58481 |
| peak_rss_mib | 40.8571 | 40.8286 |
| work_rss_mib | 0 | 0 |
