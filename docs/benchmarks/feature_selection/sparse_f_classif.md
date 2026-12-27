---
schema: sanguine-bench/v1
case: sparse_f_classif
module: feature_selection
features: feature_selection.f_classif
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 1.25e-12
max_rel_error: 1.25e-12
heap_allocs_per_run: 41
heap_bytes_per_run: 1068124
---

# sparse_f_classif

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 148 | 2.00913 | 1.84392 | 2.28625 | 6.18191 | 303.4 | 81.812 | 21.2709 | 120.062 | 5.9375 |
| sklearn | 34 | 8.90535 | 8.72754 | 9.14079 | 7.49531 | 83.96 | 118.898 | 31.4576 | 315.203 | 64.6094 |
| sklearn_1t | 34 | 8.91915 | 8.75779 | 9.14554 | 7.45303 | 83.392 | 118.913 | 31.6662 | 315.234 | 64.5938 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.43245 | 4.43932 |
| cpu_ms | 1.21246 | 1.20562 |
| minstructions | 1.45331 | 1.45349 |
| peak_rss_mib | 2.62533 | 2.62559 |
| work_rss_mib | 10.8816 | 10.8789 |
