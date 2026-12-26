---
schema: sanguine-bench/v1
case: auc
module: metrics
features: metrics.auc
workload: A curve of 50000 points
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 6.18e-11
max_rel_error: 2.49e-15
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# auc

A curve of 50000 points

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.029042 | 0.028916 | 0.030917 | 0.0293538 | 99.5984 | 0.363359 | 0.117939 | 3.01562 | 0.046875 |
| sklearn | 3186 | 0.09225 | 0.088125 | 0.098292 | 0.0814041 | 86.6637 | 1.75455 | 0.346545 | 136.234 | 1.21875 |
| sklearn_1t | 3116 | 0.095792 | 0.092417 | 0.099208 | 0.0748803 | 77.9375 | 1.69917 | 0.330841 | 135.047 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 3.17643 | 3.2984 |
| cpu_ms | 2.77321 | 2.55096 |
| minstructions | 4.8287 | 4.67627 |
| peak_rss_mib | 45.1762 | 44.7824 |
| work_rss_mib | 26 | 0 |
