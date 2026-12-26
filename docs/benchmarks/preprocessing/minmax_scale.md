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
| sanguine | 808 | 0.372792 | 0.353167 | 0.379875 | 0.371743 | 100.109 | 11.5762 | 1.50254 | 15.6094 | 6.42188 |
| sklearn | 328 | 0.911646 | 0.897333 | 0.935125 | 0.79114 | 86.4532 | 20.7103 | 3.39651 | 147.812 | 6.35938 |
| sklearn_1t | 329 | 0.911041 | 0.893334 | 0.924459 | 0.845452 | 92.6513 | 21.393 | 3.52366 | 147.734 | 6.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.44545 | 2.44383 |
| cpu_ms | 2.12819 | 2.27429 |
| minstructions | 1.78904 | 1.84801 |
| peak_rss_mib | 9.46947 | 9.46446 |
| work_rss_mib | 0.990268 | 0.978102 |
