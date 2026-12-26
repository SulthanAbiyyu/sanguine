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
max_abs_error: 4.44e-16
max_rel_error: 3.89e-16
heap_allocs_per_run: 5
heap_bytes_per_run: 3205608
---

# random_state

100000 normal draws, then 100000 uniform draws, from one seeded generator

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 461 | 0.653042 | 0.615125 | 0.6845 | 0.650833 | 99.9585 | 15.3309 | 2.62726 | 7.4375 | 5.59375 |
| sklearn | 255 | 1.157 | 1.12479 | 1.28029 | 0.926648 | 78.6931 | 19.9876 | 4.15059 | 136.875 | 1.71875 |
| sklearn_1t | 248 | 1.19067 | 1.16375 | 1.27479 | 0.958289 | 79.0893 | 20.3774 | 4.27499 | 137.328 | 2.20312 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.77171 | 1.82326 |
| cpu_ms | 1.42379 | 1.4724 |
| minstructions | 1.30374 | 1.32917 |
| peak_rss_mib | 18.4034 | 18.4643 |
| work_rss_mib | 0.307263 | 0.393855 |
