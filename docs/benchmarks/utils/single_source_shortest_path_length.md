---
schema: sanguine-bench/v1
case: single_source_shortest_path_length
module: utils
features: utils.graph.single_source_shortest_path_length
workload: 10000 nodes with 3 steps out of each
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 0
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 27
heap_bytes_per_run: 684488
---

# single_source_shortest_path_length

10000 nodes with 3 steps out of each

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 4708 | 0.063125 | 0.059708 | 0.067833 | 0.0635602 | 99.8538 | 1.13556 | 0.256857 | 7.6875 | 0.78125 |
| sklearn | 36 | 6.32406 | 6.17033 | 16.0711 | 6.24076 | 74.4724 | 156.63 | 28.6363 | 152.406 | 2.53125 |
| sklearn_1t | 36 | 6.34431 | 6.22283 | 15.7563 | 6.46973 | 76.8442 | 157.604 | 29.1965 | 152.359 | 2.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 100.183 | 100.504 |
| cpu_ms | 98.1865 | 101.789 |
| minstructions | 137.932 | 138.79 |
| peak_rss_mib | 19.8252 | 19.8191 |
| work_rss_mib | 3.24 | 2.92 |
