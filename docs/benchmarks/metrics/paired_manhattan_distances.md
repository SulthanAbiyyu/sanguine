---
schema: sanguine-bench/v1
case: paired_manhattan_distances
module: metrics
features: metrics.pairwise.paired_manhattan_distances
workload: 20000 row pairs, 20 columns
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.07e-14
max_rel_error: 5.24e-16
heap_allocs_per_run: 1
heap_bytes_per_run: 160008
---

# paired_manhattan_distances

20000 row pairs, 20 columns

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1647 | 0.185708 | 0.153291 | 0.1905 | 0.369668 | 203.107 | 9.45762 | 1.25676 | 8.9375 | 0.921875 |
| sklearn | 729 | 0.406375 | 0.3965 | 0.454208 | 0.379832 | 92.2468 | 9.44079 | 1.50973 | 147.219 | 6.34375 |
| sklearn_1t | 731 | 0.408125 | 0.397667 | 0.424792 | 0.351643 | 85.6724 | 9.45024 | 1.52008 | 147.219 | 6.1875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.18825 | 2.19767 |
| cpu_ms | 1.02749 | 0.951241 |
| minstructions | 0.998221 | 0.999219 |
| peak_rss_mib | 16.472 | 16.472 |
| work_rss_mib | 6.88136 | 6.71186 |
