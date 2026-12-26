---
schema: sanguine-bench/v1
case: random_state
module: random
features: none
workload: 100000 normal draws, then 100000 uniform draws, from one seeded generator
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-14
max_abs_error: 3.89e-16
max_rel_error: 3.89e-16
heap_allocs_per_run: 4
heap_bytes_per_run: 3203104
---

# random_state

100000 normal draws, then 100000 uniform draws, from one seeded generator

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 236 | 1.20673 | 1.10642 | 1.71871 | 1.28893 | 101.116 | 30.6778 | 4.9097 | 7.01562 | 5.5 |
| sklearn | 255 | 1.16538 | 1.11446 | 1.26638 | 1.19153 | 101.027 | 20.502 | 4.78804 | 42.9531 | 8.0625 |
| sklearn_1t | 258 | 1.15481 | 1.09817 | 1.24113 | 1.18969 | 101.952 | 20.5157 | 4.82866 | 42.9219 | 7.89062 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 0.96573 | 0.956977 |
| cpu_ms | 0.924433 | 0.923005 |
| minstructions | 0.668302 | 0.668748 |
| peak_rss_mib | 6.12249 | 6.11804 |
| work_rss_mib | 1.46591 | 1.43466 |
