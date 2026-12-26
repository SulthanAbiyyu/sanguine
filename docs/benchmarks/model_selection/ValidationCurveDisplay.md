---
schema: sanguine-bench/v1
case: ValidationCurveDisplay
module: model_selection
features: model_selection.ValidationCurveDisplay
workload: Ridge on 20000 rows, 20 columns, 5 divisions; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 335
heap_bytes_per_run: 24616440
---

# ValidationCurveDisplay

Ridge on 20000 rows, 20 columns, 5 divisions; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 50 | 6.01985 | 5.95821 | 6.07175 | 6.01792 | 99.8141 | 126.903 | 21.4209 | 13.8438 | 4.03125 |
| sklearn | 16 | 19.3856 | 19.1223 | 19.766 | 17.4709 | 90.1109 | 346.79 | 70.6137 | 162.531 | 5.35938 |
| sklearn_1t | 14 | 22.5162 | 20.4131 | 26.7262 | 40.3351 | 175.925 | 346.888 | 125.877 | 164.062 | 6.875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.22027 | 3.74033 |
| cpu_ms | 2.90315 | 6.7025 |
| minstructions | 2.73272 | 2.73349 |
| peak_rss_mib | 11.7404 | 11.851 |
| work_rss_mib | 1.32946 | 1.70543 |
