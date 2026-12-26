---
schema: sanguine-bench/v1
case: HistGradientBoostingRegressor
module: ensemble
features: ensemble.HistGradientBoostingRegressor
workload: 100000 rows, 20 columns, 100 trees with 31 leaves, fit and predict
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 24531
heap_bytes_per_run: 77294084
---

# HistGradientBoostingRegressor

100000 rows, 20 columns, 100 trees with 31 leaves, fit and predict

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5 | 425.199 | 392.718 | 467.008 | 1356.98 | 316.385 | 8893.16 | 2666.76 | 76.75 | 52.625 |
| sklearn | 5 | 1266.19 | 963.789 | 1400.99 | 7293.84 | 590.54 | 46616.6 | 14904.6 | 200.062 | 30.375 |
| sklearn_1t | 5 | 799.221 | 718.636 | 893.456 | 549.137 | 68.6984 | 7724.32 | 1937.43 | 194.078 | 22.8281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.97789 | 1.87964 |
| cpu_ms | 5.37506 | 0.404676 |
| minstructions | 5.24185 | 0.868569 |
| peak_rss_mib | 2.60668 | 2.52871 |
| work_rss_mib | 0.577197 | 0.433789 |
