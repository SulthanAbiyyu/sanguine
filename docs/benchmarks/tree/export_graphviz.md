---
schema: sanguine-bench/v1
case: export_graphviz
module: tree
features: tree.export_graphviz
workload: the tree of 20000 rows and 20 columns with at least 20 rows per leaf, in color
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1627
heap_bytes_per_run: 4522128
---

# export_graphviz

the tree of 20000 rows and 20 columns with at least 20 rows per leaf, in color

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 642 | 0.465229 | 0.45875 | 0.481792 | 0.464002 | 99.2355 | 9.38709 | 1.87745 | 20.9531 | 0.875 |
| sklearn | 13 | 24.8316 | 24.5599 | 25.1663 | 21.9279 | 88.2816 | 464.218 | 93.2029 | 153.922 | 0.046875 |
| sklearn_1t | 12 | 25.1137 | 24.8298 | 25.8965 | 21.1454 | 83.8973 | 465.567 | 92.3292 | 154.094 | 0.375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 53.3751 | 53.9814 |
| cpu_ms | 47.2582 | 45.5718 |
| minstructions | 49.4528 | 49.5965 |
| peak_rss_mib | 7.34601 | 7.35421 |
| work_rss_mib | 0.0535714 | 0.428571 |
