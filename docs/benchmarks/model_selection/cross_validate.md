---
schema: sanguine-bench/v1
case: cross_validate
module: model_selection
features: model_selection.cross_validate
workload: 20000 rows, 20 columns, 5 splits, ridge
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 228
heap_bytes_per_run: 19548976
---

# cross_validate

20000 rows, 20 columns, 5 splits, ridge

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 104 | 2.89994 | 2.88883 | 2.93996 | 2.89804 | 99.7064 | 76.3668 | 10.6578 | 13.125 | 3.65625 |
| sklearn | 47 | 6.4375 | 6.30571 | 6.61408 | 5.19548 | 80.5758 | 116.013 | 22.1772 | 148.25 | 5.15625 |
| sklearn_1t | 47 | 6.45613 | 6.28071 | 6.77267 | 5.24863 | 81.0792 | 115.868 | 22.3752 | 148.484 | 5.20312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.21988 | 2.2263 |
| cpu_ms | 1.79276 | 1.8111 |
| minstructions | 1.51915 | 1.51725 |
| peak_rss_mib | 11.2952 | 11.3131 |
| work_rss_mib | 1.41026 | 1.42308 |
