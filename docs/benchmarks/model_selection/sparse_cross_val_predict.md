---
schema: sanguine-bench/v1
case: sparse_cross_val_predict
module: model_selection
features: model_selection.cross_val_predict
workload: 10000 rows, 2000 columns, 40 values a row, Ridge
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 1.56e-13
max_rel_error: 4.88e-14
heap_allocs_per_run: 1587
heap_bytes_per_run: 62544616
---

# sparse_cross_val_predict

10000 rows, 2000 columns, 40 values a row, Ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 7 | 46.5641 | 46.5258 | 50.3166 | 47.4071 | 99.5716 | 1460.09 | 187.659 | 28.2344 | 6.17188 |
| sklearn | 5 | 68.9247 | 68.6822 | 69.0798 | 66.661 | 96.8043 | 1335.71 | 260.361 | 161.172 | 3.95312 |
| sklearn_1t | 5 | 68.8298 | 68.7094 | 69.1158 | 61.431 | 89.1981 | 1346.88 | 248.356 | 161.016 | 3.78125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.48021 | 1.47817 |
| cpu_ms | 1.40614 | 1.29582 |
| minstructions | 0.914818 | 0.922463 |
| peak_rss_mib | 5.70836 | 5.70282 |
| work_rss_mib | 0.640506 | 0.612658 |
