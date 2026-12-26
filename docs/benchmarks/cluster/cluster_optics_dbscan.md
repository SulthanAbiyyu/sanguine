---
schema: sanguine-bench/v1
case: cluster_optics_dbscan
module: cluster
features: cluster.cluster_optics_dbscan
workload: 1000000 rows
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 8000008
---

# cluster_optics_dbscan

1000000 rows

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 85 | 3.445 | 3.24717 | 4.03675 | 3.57188 | 100.75 | 24.7401 | 14.3875 | 67 | 15.3281 |
| sklearn | 37 | 7.76458 | 7.5125 | 9.87075 | 6.34547 | 77.7219 | 82.6602 | 26.8479 | 205.312 | 25.9531 |
| sklearn_1t | 40 | 7.56575 | 7.4505 | 7.80013 | 6.36705 | 83.8382 | 86.6364 | 27.4809 | 205.469 | 25.7656 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.25387 | 2.19615 |
| cpu_ms | 1.77651 | 1.78255 |
| minstructions | 3.34114 | 3.50186 |
| peak_rss_mib | 3.06437 | 3.0667 |
| work_rss_mib | 1.69317 | 1.68094 |
