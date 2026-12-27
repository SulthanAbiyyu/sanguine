---
schema: sanguine-bench/v1
case: sparse_scale
module: preprocessing
features: preprocessing.scale
workload: 50000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 4.18e-11
max_rel_error: 8.88e-15
heap_allocs_per_run: 35
heap_bytes_per_run: 40982416
---

# sparse_scale

50000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 28 | 10.6794 | 10.2279 | 11.3706 | 10.6237 | 99.0953 | 267.239 | 42.5861 | 114.797 | 0.640625 |
| sklearn | 15 | 20.2125 | 19.7245 | 22.8457 | 14.3713 | 69.935 | 175.701 | 63.8683 | 252.688 | 0.015625 |
| sklearn_1t | 15 | 20.3409 | 19.575 | 21.0477 | 14.9089 | 73.3061 | 177.757 | 65.7531 | 252.797 | 0.046875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.89266 | 1.90468 |
| cpu_ms | 1.35277 | 1.40337 |
| minstructions | 0.657467 | 0.66516 |
| peak_rss_mib | 2.20117 | 2.20212 |
| work_rss_mib | 0.0243902 | 0.0731707 |
