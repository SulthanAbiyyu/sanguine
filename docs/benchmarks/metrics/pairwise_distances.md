---
schema: sanguine-bench/v1
case: pairwise_distances
module: metrics
features: metrics.pairwise_distances
workload: 1000 by 1000 rows, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 8.88e-16
max_rel_error: 3.49e-16
heap_allocs_per_run: 2
heap_bytes_per_run: 8161296
---

# pairwise_distances

1000 by 1000 rows, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 147 | 2.02738 | 2.02392 | 2.11404 | 2.04951 | 100.2 | 40.5016 | 8.24187 | 17.5781 | 15.5781 |
| sklearn | 79 | 3.80854 | 3.72038 | 3.89521 | 3.28236 | 85.8957 | 128.57 | 14.1118 | 148.719 | 14.8594 |
| sklearn_1t | 79 | 3.80792 | 3.71775 | 3.89188 | 3.12045 | 81.691 | 127.387 | 13.7205 | 149 | 15.0781 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.87856 | 1.87825 |
| cpu_ms | 1.60154 | 1.52254 |
| minstructions | 3.17445 | 3.14523 |
| peak_rss_mib | 8.46044 | 8.47644 |
| work_rss_mib | 0.953862 | 0.967904 |
