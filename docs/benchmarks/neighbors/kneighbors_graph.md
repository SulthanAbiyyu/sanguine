---
schema: sanguine-bench/v1
case: kneighbors_graph
module: neighbors
features: neighbors.kneighbors_graph
workload: 20000 rows, 3 columns, 5 neighbours
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.3e-16
max_rel_error: 4.3e-16
heap_allocs_per_run: 5189
heap_bytes_per_run: 9035240
---

# kneighbors_graph

20000 rows, 3 columns, 5 neighbours

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 49 | 6.11025 | 5.86804 | 6.40096 | 30.7183 | 500.831 | 338.991 | 102.748 | 14.5781 | 7.95312 |
| sklearn | 13 | 24.2283 | 23.2771 | 25.2327 | 18.5842 | 76.8759 | 355.866 | 81.953 | 149 | 2.84375 |
| sklearn_1t | 13 | 24.2889 | 23.2781 | 25.277 | 17.7509 | 72.9983 | 367.367 | 79.9852 | 149.125 | 3.04688 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.96519 | 3.97511 |
| cpu_ms | 0.604988 | 0.577862 |
| minstructions | 1.04978 | 1.08371 |
| peak_rss_mib | 10.2208 | 10.2294 |
| work_rss_mib | 0.357564 | 0.383104 |
