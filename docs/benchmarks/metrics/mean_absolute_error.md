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
| sanguine | 10000 | 0.017417 | 0.017333 | 0.021791 | 0.0187893 | 98.7792 | 0.676303 | 0.073724 | 4.0625 | 0.078125 |
| sklearn | 1944 | 0.152833 | 0.146667 | 0.161125 | 0.143622 | 93.1936 | 2.80034 | 0.599013 | 134.172 | 0 |
| sklearn_1t | 1978 | 0.151042 | 0.145791 | 0.155375 | 0.124685 | 82.3245 | 2.80653 | 0.543483 | 135.141 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 8.77493 | 8.6721 |
| cpu_ms | 7.64382 | 6.63593 |
| minstructions | 4.14066 | 4.14982 |
| peak_rss_mib | 33.0269 | 33.2654 |
| work_rss_mib | 0 | 0 |
