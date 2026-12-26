---
schema: sanguine-bench/v1
case: make_spd_matrix
module: datasets
features: datasets.make_spd_matrix
workload: 200 rows, compared by trace and size
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 5.82e-11
max_rel_error: 1.45e-15
heap_allocs_per_run: 244
heap_bytes_per_run: 4640944
---

# make_spd_matrix

200 rows, compared by trace and size

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 168 | 1.78894 | 1.76217 | 1.8345 | 1.78669 | 99.7404 | 35.1862 | 6.93915 | 8.15625 | 2.03125 |
| sklearn | 107 | 2.82279 | 2.72017 | 2.8945 | 2.42896 | 85.8854 | 36.548 | 9.1267 | 145.281 | 0.734375 |
| sklearn_1t | 107 | 2.81033 | 2.74129 | 2.87454 | 2.33942 | 83.1667 | 35.5872 | 8.88942 | 144.734 | 0.140625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.57791 | 1.57095 |
| cpu_ms | 1.35947 | 1.30936 |
| minstructions | 1.0387 | 1.0114 |
| peak_rss_mib | 17.8123 | 17.7452 |
| work_rss_mib | 0.361538 | 0.0692308 |
