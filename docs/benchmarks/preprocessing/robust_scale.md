---
schema: sanguine-bench/v1
case: robust_scale
module: preprocessing
features: preprocessing.robust_scale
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

# robust_scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 107 | 2.81158 | 2.79575 | 2.85867 | 2.83042 | 100.439 | 58.6581 | 11.4199 | 15.6719 | 6.45312 |
| sklearn | 34 | 8.978 | 8.93842 | 9.31254 | 7.16571 | 79.4383 | 52.3687 | 31.519 | 149.844 | 6.6875 |
| sklearn_1t | 34 | 9.02869 | 8.94496 | 9.22833 | 7.1838 | 79.3659 | 53.0782 | 31.6959 | 149.453 | 5.96875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.19322 | 3.21125 |
| cpu_ms | 2.53168 | 2.53807 |
| minstructions | 0.892779 | 0.904874 |
| peak_rss_mib | 9.56132 | 9.53639 |
| work_rss_mib | 1.03632 | 0.924939 |
