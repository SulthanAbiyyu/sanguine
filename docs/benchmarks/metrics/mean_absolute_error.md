---
schema: sanguine-bench/v1
case: mean_absolute_error
module: metrics
features: metrics.mean_absolute_error
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 4.16e-17
max_rel_error: 4.16e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_absolute_error

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 10000 | 0.017416 | 0.017333 | 0.0175 | 0.0173326 | 99.4126 | 0.675603 | 0.0703825 | 4.03125 | 0.078125 |
| sklearn | 1947 | 0.153375 | 0.148209 | 0.158458 | 0.125482 | 81.5491 | 2.82433 | 0.551842 | 135.547 | 0.46875 |
| sklearn_1t | 1971 | 0.1515 | 0.146916 | 0.156542 | 0.134157 | 88.2795 | 2.80629 | 0.569327 | 134.969 | 0.109375 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.80656 | 8.6989 |
| cpu_ms | 7.23964 | 7.74018 |
| minstructions | 4.18046 | 4.15376 |
| peak_rss_mib | 33.624 | 33.4806 |
| work_rss_mib | 6 | 1.4 |
