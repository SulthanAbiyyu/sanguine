---
schema: sanguine-bench/v1
case: sparse_HalvingGridSearchCV
module: model_selection
features: model_selection.HalvingGridSearchCV
workload: 5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 12694
heap_bytes_per_run: 13228600
---

# sparse_HalvingGridSearchCV

5000 rows, 500 columns, 20 values a row, Ridge, 3 penalties

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 15 | 20.4274 | 20.3071 | 21.3525 | 20.5266 | 99.6616 | 676.172 | 82.4308 | 11.0312 | 1.14062 |
| sklearn | 5 | 92.1222 | 91.6755 | 92.7265 | 83.0482 | 90.1239 | 1565.08 | 340.301 | 141.391 | 0.625 |
| sklearn_1t | 5 | 89.7375 | 89.609 | 91.7874 | 81.402 | 90.3013 | 1562.65 | 332.341 | 141.547 | 0.640625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.50973 | 4.39299 |
| cpu_ms | 4.04589 | 3.96569 |
| minstructions | 2.31462 | 2.31103 |
| peak_rss_mib | 12.8173 | 12.8314 |
| work_rss_mib | 0.547945 | 0.561644 |
