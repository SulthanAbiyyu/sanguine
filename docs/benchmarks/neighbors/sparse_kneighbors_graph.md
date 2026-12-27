---
schema: sanguine-bench/v1
case: sparse_kneighbors_graph
module: neighbors
features: neighbors.kneighbors_graph
workload: 6000 rows, 2000 columns, 20 values a row
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-08
max_abs_error: 7.11e-15
max_rel_error: 3.06e-16
heap_allocs_per_run: 2432
heap_bytes_per_run: 39504912
---

# sparse_kneighbors_graph

6000 rows, 2000 columns, 20 values a row

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 19 | 16.59 | 12.7453 | 21.613 | 132.907 | 808.419 | 1602.24 | 351.517 | 21.7188 | 11.2969 |
| sklearn | 5 | 308.335 | 296.519 | 351.626 | 341.381 | 106.699 | 1576.71 | 1095.09 | 692.312 | 552.078 |
| sklearn_1t | 5 | 473.154 | 431.731 | 539.722 | 515.947 | 106.744 | 1689.35 | 1175.63 | 691.219 | 550.953 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 18.5855 | 28.5203 |
| cpu_ms | 2.56857 | 3.88201 |
| minstructions | 0.984067 | 1.05437 |
| peak_rss_mib | 31.8763 | 31.8259 |
| work_rss_mib | 48.87 | 48.7704 |
