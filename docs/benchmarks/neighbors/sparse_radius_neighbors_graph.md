---
schema: sanguine-bench/v1
case: sparse_radius_neighbors_graph
module: neighbors
features: neighbors.radius_neighbors_graph
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 5208
heap_bytes_per_run: 69356792
---

# sparse_radius_neighbors_graph

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 18 | 16.5092 | 14.5821 | 20.4809 | 113.793 | 671.549 | 1373.85 | 335.027 | 51.0781 | 40.7188 |
| sklearn | 5 | 87.527 | 86.2382 | 88.4811 | 100.868 | 115.387 | 1255.8 | 320.122 | 436.375 | 296.125 |
| sklearn_1t | 5 | 79.297 | 77.624 | 94.6278 | 70.7082 | 86.0347 | 1255.57 | 313.457 | 436.344 | 296.125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.30172 | 4.80321 |
| cpu_ms | 0.886417 | 0.621377 |
| minstructions | 0.91407 | 0.913902 |
| peak_rss_mib | 8.54329 | 8.54267 |
| work_rss_mib | 7.27245 | 7.27245 |
