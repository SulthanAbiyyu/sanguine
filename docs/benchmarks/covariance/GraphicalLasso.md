---
schema: sanguine-bench/v1
case: GraphicalLasso
module: covariance
features: covariance.GraphicalLasso
workload: 1000 rows, 100 columns in a chain, alpha 0.05, gap below 1e-8
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-05
max_abs_error: 3.51e-11
max_rel_error: 3.51e-11
heap_allocs_per_run: 3053
heap_bytes_per_run: 4040512
---

# GraphicalLasso

1000 rows, 100 columns in a chain, alpha 0.05, gap below 1e-8

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 36 | 8.46367 | 8.44608 | 8.57029 | 8.43376 | 99.5548 | 209.584 | 34.1438 | 8.04688 | 1.09375 |
| sklearn | 7 | 43.8064 | 43.6886 | 44.0989 | 34.6643 | 79.0708 | 625.616 | 121.654 | 151.172 | 0.109375 |
| sklearn_1t | 7 | 43.4561 | 42.9919 | 44.1741 | 33.9541 | 77.9372 | 620.615 | 118.887 | 151.203 | 0.15625 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.17582 | 5.13443 |
| cpu_ms | 4.11018 | 4.02598 |
| minstructions | 2.98504 | 2.96118 |
| peak_rss_mib | 18.7864 | 18.7903 |
| work_rss_mib | 0.1 | 0.142857 |
