---
schema: sanguine-bench/v1
case: haversine_distances
module: metrics
features: metrics.pairwise.haversine_distances
workload: 1000 by 1000 positions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-15
max_rel_error: 8.75e-16
heap_allocs_per_run: 4
heap_bytes_per_run: 8072224
---

# haversine_distances

1000 by 1000 positions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 52 | 5.76875 | 5.71104 | 5.81204 | 5.78185 | 100.085 | 100.384 | 23.352 | 17.1875 | 15.5 |
| sklearn | 14 | 21.8557 | 21.7462 | 22.366 | 17.9207 | 81.8017 | 297.329 | 77.4335 | 149.047 | 15.1562 |
| sklearn_1t | 14 | 22.0384 | 21.825 | 23.297 | 19.5349 | 87.9122 | 297.948 | 81.7005 | 148.797 | 15.0469 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.78863 | 3.8203 |
| cpu_ms | 3.09948 | 3.37865 |
| minstructions | 2.96192 | 2.96809 |
| peak_rss_mib | 8.67182 | 8.65727 |
| work_rss_mib | 0.977823 | 0.970766 |
