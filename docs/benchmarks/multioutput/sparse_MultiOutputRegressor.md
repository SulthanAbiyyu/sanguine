---
schema: sanguine-bench/v1
case: sparse_MultiOutputRegressor
module: multioutput
features: multioutput.MultiOutputRegressor
workload: 5000 rows, 1000 columns, 30 values a row, 4 targets, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.42e-14
max_rel_error: 4.39e-15
heap_allocs_per_run: 1063
heap_bytes_per_run: 11987280
---

# sparse_MultiOutputRegressor

5000 rows, 1000 columns, 30 values a row, 4 targets, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.8523 | 20.5584 | 22.0199 | 20.9804 | 99.0985 | 553.716 | 71.0939 | 12.875 | 0.53125 |
| sklearn | 11 | 27.6505 | 27.1117 | 27.8461 | 0.749417 | 2.72204 | 524.03 | 95.002 | 145.656 | 0.28125 |
| sklearn_1t | 12 | 27.2276 | 26.9755 | 27.7804 | 0 | 0 | 518.22 | 92.2682 | 145.688 | 0.328125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.32602 | 1.30574 |
| cpu_ms | 0.0357199 | 0 |
| minstructions | 0.946387 | 0.935894 |
| peak_rss_mib | 11.3131 | 11.3155 |
| work_rss_mib | 0.529412 | 0.617647 |
