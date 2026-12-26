---
schema: sanguine-bench/v1
case: LassoLarsIC
module: linear_model
features: linear_model.LassoLarsIC
workload: 20000 rows, 100 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 3.73e-14
max_rel_error: 1.73e-14
heap_allocs_per_run: 1219
heap_bytes_per_run: 18814592
---

# LassoLarsIC

20000 rows, 100 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 50 | 6.0356 | 5.88179 | 6.16446 | 6.02159 | 99.8171 | 143.647 | 23.7295 | 38.9375 | 17.2031 |
| sklearn | 11 | 29.3882 | 28.7494 | 31.0758 | 62.8033 | 212.737 | 558.121 | 218.218 | 219.734 | 65.3281 |
| sklearn_1t | 9 | 35.0857 | 34.8967 | 35.9975 | 30.1917 | 85.876 | 456.4 | 125.123 | 218.562 | 64.0625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.86915 | 5.81312 |
| cpu_ms | 10.4297 | 5.01391 |
| minstructions | 3.88536 | 3.17723 |
| peak_rss_mib | 5.64326 | 5.61316 |
| work_rss_mib | 3.79746 | 3.72389 |
