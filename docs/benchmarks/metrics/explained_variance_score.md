---
schema: sanguine-bench/v1
case: explained_variance_score
module: metrics
features: metrics.explained_variance_score
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# explained_variance_score

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 5170 | 0.056584 | 0.055666 | 0.0625 | 0.0575809 | 99.2643 | 2.15194 | 0.228198 | 4.07812 | 0.109375 |
| sklearn | 1095 | 0.272833 | 0.267584 | 0.281458 | 0.225793 | 82.4899 | 5.28484 | 0.967346 | 134.984 | 0 |
| sklearn_1t | 1054 | 0.285375 | 0.268416 | 0.29675 | 0.201359 | 70.8046 | 5.11932 | 0.886367 | 134.953 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 4.82173 | 5.04339 |
| cpu_ms | 3.92131 | 3.49698 |
| minstructions | 2.45585 | 2.37893 |
| peak_rss_mib | 33.0996 | 33.092 |
| work_rss_mib | 0 | 0 |
