---
schema: sanguine-bench/v1
case: watching_HistGradientBoostingRegressor
module: ensemble
features: ensemble.HistGradientBoostingRegressor
workload: 80000 rows to learn from and 20000 to watch, 20 columns, up to 100 trees, fit and predict
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 26295
heap_bytes_per_run: 87027024
---

# watching_HistGradientBoostingRegressor

80000 rows to learn from and 20000 to watch, 20 columns, up to 100 trees, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 245.322 | 238.122 | 276.388 | 754.658 | 300.447 | 8749.46 | 2529.91 | 88.5781 | 48.3594 |
| sklearn | 5 | 494.059 | 463.563 | 559.342 | 4199.08 | 834.179 | 48465.4 | 13134.6 | 170.203 | 16.1094 |
| sklearn_1t | 5 | 579.672 | 530.728 | 662.214 | 613.401 | 104.993 | 7588.99 | 2348.25 | 165.609 | 11.5 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.01392 | 2.3629 |
| cpu_ms | 5.56422 | 0.812821 |
| minstructions | 5.53925 | 0.867366 |
| peak_rss_mib | 1.9215 | 1.86964 |
| work_rss_mib | 0.333118 | 0.237803 |
