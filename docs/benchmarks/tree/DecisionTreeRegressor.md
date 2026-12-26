---
schema: sanguine-bench/v1
case: DecisionTreeRegressor
module: tree
features: tree.DecisionTreeRegressor
workload: 20000 rows, 20 columns, at least 5 rows per leaf, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 1.33e-15
max_rel_error: 1.33e-15
heap_allocs_per_run: 13395
heap_bytes_per_run: 17196692
---

# DecisionTreeRegressor

20000 rows, 20 columns, at least 5 rows per leaf, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 16 | 19.9493 | 19.6955 | 20.2168 | 32.7561 | 164.276 | 580.594 | 121.278 | 21.7188 | 12.0469 |
| sklearn | 5 | 291.52 | 290.929 | 293.273 | 280.111 | 96.0134 | 2435.44 | 1145.66 | 153.891 | 2 |
| sklearn_1t | 5 | 290.567 | 290.166 | 306.832 | 278.288 | 94.6602 | 2451.26 | 1136 | 153.547 | 1.46875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.6131 | 14.5653 |
| cpu_ms | 8.55141 | 8.49577 |
| minstructions | 4.19475 | 4.22198 |
| peak_rss_mib | 7.08561 | 7.06978 |
| work_rss_mib | 0.166018 | 0.12192 |
