---
schema: sanguine-bench/v1
case: GridSearchCV
module: model_selection
features: model_selection.GridSearchCV
workload: 20000 rows, 20 columns, 5 splits, ridge with 9 settings
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 1200
heap_bytes_per_run: 30140640
---

# GridSearchCV

20000 rows, 20 columns, 5 splits, ridge with 9 settings

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 17 | 17.9312 | 17.8705 | 18.0057 | 17.9159 | 99.9066 | 452.914 | 62.6557 | 13.2188 | 3.67188 |
| sklearn | 7 | 47.2822 | 46.975 | 47.5292 | 40.9841 | 86.6895 | 861.917 | 171.766 | 151.688 | 8.5625 |
| sklearn_1t | 7 | 47.296 | 47.0709 | 47.8588 | 41.771 | 88.1835 | 871.642 | 174.005 | 151.609 | 8.46875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.63686 | 2.63763 |
| cpu_ms | 2.28758 | 2.3315 |
| minstructions | 1.90305 | 1.92452 |
| peak_rss_mib | 11.4752 | 11.4693 |
| work_rss_mib | 2.33191 | 2.30638 |
