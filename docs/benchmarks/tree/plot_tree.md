---
schema: sanguine-bench/v1
case: plot_tree
module: tree
features: tree.plot_tree
workload: the tree of 5000 rows and 20 columns with at least 20 rows per leaf
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 453
heap_bytes_per_run: 161944
---

# plot_tree

the tree of 5000 rows and 20 columns with at least 20 rows per leaf

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 3531 | 0.082167 | 0.078791 | 0.091792 | 0.0834972 | 98.2152 | 1.46609 | 0.329069 | 11.3125 | 0.59375 |
| sklearn | 48 | 5.89352 | 5.80363 | 6.71158 | 5.81988 | 92.8865 | 111.9 | 24.2505 | 150.953 | 1.01562 |
| sklearn_1t | 49 | 5.77808 | 5.67354 | 6.45079 | 4.4175 | 72.0332 | 110.413 | 20.2513 | 150.75 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 71.7261 | 70.3212 |
| cpu_ms | 69.7015 | 52.906 |
| minstructions | 76.3257 | 75.3114 |
| peak_rss_mib | 13.3439 | 13.326 |
| work_rss_mib | 1.71053 | 0 |
