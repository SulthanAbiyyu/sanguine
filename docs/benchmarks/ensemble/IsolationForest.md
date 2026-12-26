---
schema: sanguine-bench/v1
case: IsolationForest
module: ensemble
features: ensemble.IsolationForest
workload: 50000 rows, 20 columns, 100 trees, fit and score
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.67e-16
max_rel_error: 1.67e-16
heap_allocs_per_run: 4195
heap_bytes_per_run: 9326056
---

# IsolationForest

50000 rows, 20 columns, 100 trees, fit and score

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 28 | 11.0646 | 9.64738 | 12.0582 | 82.3491 | 748.253 | 1160.44 | 236.9 | 24.2656 | 9.35938 |
| sklearn | 5 | 196.783 | 195.066 | 225.865 | 270.661 | 132.722 | 2431.25 | 875.219 | 168.656 | 7.23438 |
| sklearn_1t | 5 | 194.55 | 194.303 | 195.689 | 145.282 | 74.6138 | 2413.04 | 739.697 | 167.438 | 5.34375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.7848 | 17.583 |
| cpu_ms | 3.28675 | 1.76422 |
| minstructions | 2.09511 | 2.07942 |
| peak_rss_mib | 6.95042 | 6.90019 |
| work_rss_mib | 0.772955 | 0.570952 |
