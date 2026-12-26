---
schema: sanguine-bench/v1
case: OPTICS
module: cluster
features: cluster.OPTICS
workload: 3000 rows, 3 columns, Manhattan distance
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1421
heap_bytes_per_run: 1533656
---

# OPTICS

3000 rows, 3 columns, Manhattan distance

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 21 | 14.7283 | 14.611 | 14.832 | 17.8048 | 120.847 | 393.928 | 68.6799 | 8.3125 | 2.0625 |
| sklearn | 5 | 677.168 | 672.139 | 698.916 | 671.339 | 98.5356 | 9767.16 | 2717.27 | 151.297 | 1.15625 |
| sklearn_1t | 5 | 679.859 | 678.275 | 688.654 | 673.087 | 98.8127 | 9821.44 | 2726.94 | 151.422 | 1.625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 45.9774 | 46.1601 |
| cpu_ms | 37.7055 | 37.8037 |
| minstructions | 24.7943 | 24.9321 |
| peak_rss_mib | 18.2011 | 18.2162 |
| work_rss_mib | 0.560606 | 0.787879 |
