---
schema: sanguine-bench/v1
case: mean_gamma_deviance
module: metrics
features: metrics.mean_gamma_deviance
workload: 100000 targets and predictions
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.47e-17
max_rel_error: 3.47e-17
heap_allocs_per_run: 1
heap_bytes_per_run: 64
---

# mean_gamma_deviance

100000 targets and predictions

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1321 | 0.225417 | 0.224458 | 0.235167 | 0.226133 | 99.5858 | 5.62543 | 0.912777 | 5.14062 | 0.078125 |
| sklearn | 635 | 0.465958 | 0.455583 | 0.507292 | 0.34858 | 73.7573 | 10.3945 | 1.57382 | 135.047 | 0 |
| sklearn_1t | 635 | 0.468 | 0.4585 | 0.495583 | 0.353818 | 74.9291 | 10.5089 | 1.61028 | 135.109 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.06709 | 2.07615 |
| cpu_ms | 1.54148 | 1.56464 |
| minstructions | 1.84777 | 1.8681 |
| peak_rss_mib | 26.2705 | 26.2827 |
| work_rss_mib | 0 | 0 |
