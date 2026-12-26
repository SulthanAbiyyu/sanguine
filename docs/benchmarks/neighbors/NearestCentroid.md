---
schema: sanguine-bench/v1
case: NearestCentroid
module: neighbors
features: neighbors.NearestCentroid
workload: 100000 rows, 20 columns, 3 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.83e-15
max_rel_error: 1.83e-15
heap_allocs_per_run: 100040
heap_bytes_per_run: 10104172
---

# NearestCentroid

100000 rows, 20 columns, 3 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 46 | 6.62171 | 6.05921 | 6.74583 | 10.0222 | 153.219 | 234.959 | 34.9369 | 30.5469 | 8.20312 |
| sklearn | 14 | 22.263 | 21.7332 | 22.7355 | 22.4907 | 101.051 | 370.909 | 90.4905 | 212.719 | 52.2344 |
| sklearn_1t | 14 | 22.687 | 22.2867 | 24.1309 | 19.1882 | 83.3861 | 369.257 | 83.5882 | 212.031 | 51.5469 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.36213 | 3.42616 |
| cpu_ms | 2.24409 | 1.91457 |
| minstructions | 1.57861 | 1.57158 |
| peak_rss_mib | 6.96368 | 6.94118 |
| work_rss_mib | 6.36762 | 6.28381 |
