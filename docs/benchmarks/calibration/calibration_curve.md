---
schema: sanguine-bench/v1
case: calibration_curve
module: calibration
features: calibration.calibration_curve
workload: 1000000 rows, 20 bins
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-09
max_abs_error: 0
max_rel_error: 0
heap_allocs_per_run: 14
heap_bytes_per_run: 2368
---

# calibration_curve

1000000 rows, 20 bins

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 52 | 5.75081 | 5.63767 | 5.91475 | 5.75291 | 99.7034 | 52.4377 | 23.2764 | 36.5312 | 0.03125 |
| sklearn | 11 | 29.411 | 29.2667 | 30.03 | 23.2374 | 78.8516 | 233.352 | 103.184 | 182.016 | 16.125 |
| sklearn_1t | 11 | 29.5463 | 29.2343 | 30.9286 | 23.5372 | 79.2541 | 234.596 | 103.908 | 182.156 | 16.2969 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 5.11424 | 5.13776 |
| cpu_ms | 4.03925 | 4.09135 |
| minstructions | 4.45008 | 4.47381 |
| peak_rss_mib | 4.98246 | 4.98631 |
| work_rss_mib | 516 | 521.5 |
