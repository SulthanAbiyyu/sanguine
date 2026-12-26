---
schema: sanguine-bench/v1
case: minmax_scale
module: preprocessing
features: preprocessing.minmax_scale
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.67e-16
max_rel_error: 1.67e-16
heap_allocs_per_run: 13
heap_bytes_per_run: 3201816
---

# minmax_scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 586 | 0.510834 | 0.505 | 0.518541 | 0.512848 | 100.197 | 13.6798 | 2.06984 | 15.6094 | 6.375 |
| sklearn | 327 | 0.915459 | 0.896167 | 0.936416 | 0.772774 | 84.0445 | 20.8506 | 3.33316 | 149.391 | 6.125 |
| sklearn_1t | 326 | 0.913917 | 0.897041 | 0.956833 | 0.795673 | 86.4215 | 21.2606 | 3.42877 | 149.25 | 6.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.79209 | 1.78907 |
| cpu_ms | 1.50683 | 1.55148 |
| minstructions | 1.52418 | 1.55416 |
| peak_rss_mib | 9.57057 | 9.56156 |
| work_rss_mib | 0.960784 | 0.95098 |
