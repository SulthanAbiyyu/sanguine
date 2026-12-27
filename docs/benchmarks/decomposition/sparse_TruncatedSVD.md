---
schema: sanguine-bench/v1
case: sparse_TruncatedSVD
module: decomposition
features: decomposition.TruncatedSVD
workload: 20000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-06
max_abs_error: 2.42e-13
max_rel_error: 4.16e-15
heap_allocs_per_run: 632
heap_bytes_per_run: 144282168
---

# sparse_TruncatedSVD

20000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10 | 32.8591 | 31.0525 | 33.9089 | 139.3 | 426.822 | 1495.12 | 390.59 | 55.6875 | 11.3281 |
| sklearn | 5 | 82.2794 | 80.8582 | 84.1269 | 72.8982 | 88.7955 | 1191.66 | 337.396 | 196.453 | 14.2969 |
| sklearn_1t | 5 | 77.2708 | 77.062 | 79.5311 | 37.529 | 48.202 | 1183.5 | 301.607 | 195.672 | 13.5312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.504 | 2.35158 |
| cpu_ms | 0.523316 | 0.26941 |
| minstructions | 0.797034 | 0.791577 |
| peak_rss_mib | 3.52778 | 3.51375 |
| work_rss_mib | 1.26207 | 1.19448 |
