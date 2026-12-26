---
schema: sanguine-bench/v1
case: radius_neighbors_graph
module: neighbors
features: neighbors.radius_neighbors_graph
workload: 20000 rows, 3 columns, radius 0.2
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-10
max_abs_error: 8e-11
max_rel_error: 1.76e-15
heap_allocs_per_run: 9460
heap_bytes_per_run: 40031912
---

# radius_neighbors_graph

20000 rows, 3 columns, radius 0.2

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 32 | 9.48871 | 9.00708 | 10.4072 | 44.9146 | 467.535 | 455.706 | 153.427 | 43.5 | 36.8281 |
| sklearn | 5 | 66.1927 | 65.1268 | 68.822 | 60.24 | 90.5358 | 1180.61 | 250.974 | 168.906 | 22.875 |
| sklearn_1t | 5 | 65.3058 | 64.8947 | 65.8628 | 56.1757 | 85.9677 | 1181.35 | 236.317 | 169.156 | 23.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 6.97595 | 6.88247 |
| cpu_ms | 1.34121 | 1.25072 |
| minstructions | 2.59072 | 2.59235 |
| peak_rss_mib | 3.8829 | 3.88865 |
| work_rss_mib | 0.621129 | 0.629614 |
