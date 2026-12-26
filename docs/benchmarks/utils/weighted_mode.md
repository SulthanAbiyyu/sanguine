---
schema: sanguine-bench/v1
case: weighted_mode
module: utils
features: utils.extmath.weighted_mode
workload: 100000 values, 5 distinct
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.82e-11
max_rel_error: 1.8e-15
heap_allocs_per_run: 6
heap_bytes_per_run: 4340
---

# weighted_mode

100000 values, 5 distinct

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1999 | 0.14975 | 0.144 | 0.15625 | 0.149811 | 99.8049 | 3.22313 | 0.603538 | 7.98438 | 0.203125 |
| sklearn | 113 | 2.65912 | 2.62508 | 2.78333 | 2.43257 | 91.0148 | 26.7974 | 9.93674 | 135.672 | 1.125 |
| sklearn_1t | 109 | 2.67896 | 2.64504 | 3.31233 | 2.34625 | 84.5156 | 26.7391 | 9.71759 | 134.5 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 17.7571 | 17.8895 |
| cpu_ms | 16.2376 | 15.6614 |
| minstructions | 8.3141 | 8.29601 |
| peak_rss_mib | 16.9922 | 16.8454 |
| work_rss_mib | 5.53846 | 0 |
