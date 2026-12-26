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
| sanguine | 2993 | 0.0965 | 0.086625 | 0.128167 | 0.0984876 | 98.26 | 1.05065 | 0.384397 | 4.0625 | 0.109375 |
| sklearn | 1971 | 0.151625 | 0.138417 | 0.1565 | 0.153713 | 101.127 | 2.74942 | 0.572538 | 134.906 | 0 |
| sklearn_1t | 1975 | 0.151458 | 0.146833 | 0.155458 | 0.142278 | 93.7868 | 2.85203 | 0.590675 | 135.078 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 1.57124 | 1.56951 |
| cpu_ms | 1.56074 | 1.44463 |
| minstructions | 2.61688 | 2.71454 |
| peak_rss_mib | 33.2077 | 33.25 |
| work_rss_mib | 0 | 0 |
