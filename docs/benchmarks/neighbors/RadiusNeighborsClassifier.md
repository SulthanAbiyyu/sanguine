---
schema: sanguine-bench/v1
case: RadiusNeighborsClassifier
module: neighbors
features: neighbors.RadiusNeighborsClassifier
workload: 20000 rows, 5 columns, 3 classes, radius 0.8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 33812
heap_bytes_per_run: 91713540
---

# RadiusNeighborsClassifier

20000 rows, 5 columns, 3 classes, radius 0.8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 6 | 52.5384 | 47.0627 | 57.5012 | 360.165 | 683.633 | 2745.65 | 1196.88 | 91.9219 | 84.7344 |
| sklearn | 5 | 215.947 | 215.282 | 218.808 | 205.446 | 94.8801 | 4157.38 | 842.92 | 181.328 | 34.2656 |
| sklearn_1t | 5 | 217.503 | 217.308 | 222.894 | 197.067 | 89.9702 | 4155.84 | 817.376 | 181.484 | 34.3281 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.11027 | 4.13988 |
| cpu_ms | 0.57042 | 0.547157 |
| minstructions | 1.51417 | 1.51361 |
| peak_rss_mib | 1.97263 | 1.97433 |
| work_rss_mib | 0.404389 | 0.405126 |
