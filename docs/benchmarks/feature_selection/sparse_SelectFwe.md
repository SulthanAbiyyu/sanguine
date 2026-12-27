---
schema: sanguine-bench/v1
case: sparse_SelectFwe
module: feature_selection
features: feature_selection.SelectFwe
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 103
heap_bytes_per_run: 60035852
---

# sparse_SelectFwe

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 53 | 5.63967 | 5.35467 | 5.90208 | 10.597 | 186.89 | 135.976 | 32.1029 | 138.781 | 24.625 |
| sklearn | 14 | 22.4565 | 21.4338 | 24.7406 | 36.3977 | 161.244 | 223.951 | 57.7425 | 323.875 | 73.2656 |
| sklearn_1t | 16 | 18.9789 | 17.8287 | 21.2162 | 38.9278 | 203.332 | 224.306 | 55.596 | 324.344 | 73.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.98188 | 3.36525 |
| cpu_ms | 3.4347 | 3.67346 |
| minstructions | 1.64699 | 1.64959 |
| peak_rss_mib | 2.33371 | 2.33709 |
| work_rss_mib | 2.97525 | 2.99048 |
