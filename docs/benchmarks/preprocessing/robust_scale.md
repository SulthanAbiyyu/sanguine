---
schema: sanguine-bench/v1
case: robust_scale
module: preprocessing
features: preprocessing.robust_scale
workload: 20000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.44e-16
max_rel_error: 3.33e-16
heap_allocs_per_run: 10
heap_bytes_per_run: 3361088
---

# robust_scale

20000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 113 | 2.66812 | 2.65017 | 2.70496 | 2.67868 | 100.186 | 57.3304 | 10.8128 | 15.625 | 6.45312 |
| sklearn | 34 | 8.8725 | 8.83038 | 9.04058 | 7.57006 | 85.1202 | 55.2394 | 32.9016 | 147.75 | 6.54688 |
| sklearn_1t | 34 | 8.86525 | 8.82275 | 9.08258 | 7.54491 | 84.7939 | 52.095 | 32.8186 | 147.375 | 5.8125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.32537 | 3.32265 |
| cpu_ms | 2.82604 | 2.81666 |
| minstructions | 0.963526 | 0.90868 |
| peak_rss_mib | 9.456 | 9.432 |
| work_rss_mib | 1.01453 | 0.900726 |
