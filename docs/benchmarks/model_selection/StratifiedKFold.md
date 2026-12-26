---
schema: sanguine-bench/v1
case: StratifiedKFold
module: model_selection
features: model_selection.StratifiedKFold
workload: 200000 rows, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 109
heap_bytes_per_run: 13033265
---

# StratifiedKFold

200000 rows, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 123 | 2.44925 | 2.17858 | 2.64167 | 2.43721 | 99.6323 | 51.6449 | 9.86141 | 11.5 | 1.20312 |
| sklearn | 27 | 11.4613 | 11.2918 | 11.8473 | 9.0215 | 78.5232 | 136.281 | 39.9246 | 150.891 | 8.82812 |
| sklearn_1t | 26 | 11.5682 | 11.4427 | 11.7826 | 9.765 | 84.2463 | 137.823 | 41.6585 | 151.719 | 9.5625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.67953 | 4.72315 |
| cpu_ms | 3.70157 | 4.00663 |
| minstructions | 2.6388 | 2.66867 |
| peak_rss_mib | 13.1209 | 13.1929 |
| work_rss_mib | 7.33766 | 7.94805 |
