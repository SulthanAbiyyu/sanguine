---
schema: sanguine-bench/v1
case: RandomizedSearchCV
module: model_selection
features: model_selection.RandomizedSearchCV
workload: 20000 rows, 20 columns, 5 splits, ridge with 9 settings
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 693
heap_bytes_per_run: 24401368
---

# RandomizedSearchCV

20000 rows, 20 columns, 5 splits, ridge with 9 settings

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 27 | 10.3301 | 10.2951 | 19.139 | 11.5491 | 101.669 | 257.793 | 38.8007 | 14.25 | 4.73438 |
| sklearn | 12 | 27.0291 | 26.6944 | 27.5185 | 23.2818 | 85.9951 | 486.529 | 96.3589 | 151.781 | 8.5 |
| sklearn_1t | 11 | 27.7828 | 26.9312 | 38.7893 | 23.5887 | 80.1495 | 493.628 | 98.891 | 151.781 | 8.73438 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.61655 | 2.6895 |
| cpu_ms | 2.01589 | 2.04246 |
| minstructions | 1.88728 | 1.91482 |
| peak_rss_mib | 10.6513 | 10.6513 |
| work_rss_mib | 1.79538 | 1.84488 |
