---
schema: sanguine-bench/v1
case: grid_to_graph
module: feature_extraction
features: feature_extraction.image.grid_to_graph
workload: 200 by 200 points
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 4
heap_bytes_per_run: 5120040
---

# grid_to_graph

200 by 200 points

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1495 | 0.199416 | 0.199208 | 0.208042 | 0.200302 | 99.8229 | 4.88066 | 0.808623 | 11.9219 | 5.59375 |
| sklearn | 198 | 1.50438 | 1.46629 | 1.569 | 1.09417 | 72.209 | 31.2164 | 4.97454 | 167.656 | 13.1719 |
| sklearn_1t | 199 | 1.50808 | 1.47063 | 1.57017 | 1.25014 | 82.6485 | 30.8828 | 5.26916 | 168.859 | 14.6406 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.5439 | 7.5625 |
| cpu_ms | 5.4626 | 6.24127 |
| minstructions | 6.39592 | 6.32759 |
| peak_rss_mib | 14.0629 | 14.1638 |
| work_rss_mib | 2.35475 | 2.61732 |
