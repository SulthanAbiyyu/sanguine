---
schema: sanguine-bench/v1
case: sparse_rbf_kernel
module: metrics
features: metrics.pairwise.rbf_kernel
workload: 2000 by 2000 rows, 5000 columns, 50 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 1.11e-16
max_rel_error: 1.11e-16
heap_allocs_per_run: 32
heap_bytes_per_run: 36977936
---

# sparse_rbf_kernel

2000 by 2000 rows, 5000 columns, 50 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 67 | 4.32521 | 3.84367 | 5.46808 | 29.486 | 651.47 | 320.886 | 70.212 | 80.4844 | 66.1406 |
| sklearn | 15 | 19.673 | 19.4312 | 23.4996 | 24.4527 | 121.494 | 328.291 | 62.6691 | 208.719 | 61.4688 |
| sklearn_1t | 17 | 17.6986 | 17.4244 | 19.9797 | 0 | 0 | 317.319 | 55.3217 | 208.312 | 60.9219 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.54846 | 4.09197 |
| cpu_ms | 0.829298 | 0 |
| minstructions | 1.02308 | 0.988884 |
| peak_rss_mib | 2.59328 | 2.58824 |
| work_rss_mib | 0.929365 | 0.921096 |
