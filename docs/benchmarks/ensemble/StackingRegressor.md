---
schema: sanguine-bench/v1
case: StackingRegressor
module: ensemble
features: ensemble.StackingRegressor
workload: 20000 rows, 20 columns, ridge regression and a tree, 5 splits
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 5.04e-14
max_rel_error: 5.04e-14
heap_allocs_per_run: 984
heap_bytes_per_run: 86985224
---

# StackingRegressor

20000 rows, 20 columns, ridge regression and a tree, 5 splits

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.2975 | 17.3842 | 22.3459 | 62.4977 | 309.641 | 496.396 | 145.394 | 26.9844 | 16.9062 |
| sklearn | 5 | 295.362 | 286.262 | 331.353 | 214.923 | 71.3931 | 1803.92 | 860.426 | 165.188 | 7.5 |
| sklearn_1t | 5 | 335.684 | 326.37 | 342.743 | 212.961 | 63.5956 | 1815.66 | 894.963 | 164.359 | 5.25 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 14.5516 | 16.5382 |
| cpu_ms | 3.43889 | 3.40749 |
| minstructions | 3.63404 | 3.65768 |
| peak_rss_mib | 6.1216 | 6.09091 |
| work_rss_mib | 0.443623 | 0.310536 |
