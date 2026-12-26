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
| sanguine | 1342 | 0.222125 | 0.220958 | 0.231916 | 0.2244 | 100.34 | 5.6016 | 0.901532 | 5.17188 | 0.09375 |
| sklearn | 591 | 0.474708 | 0.449708 | 0.719459 | 0.420883 | 82.91 | 10.5419 | 1.73998 | 135.969 | 1.17188 |
| sklearn_1t | 644 | 0.464208 | 0.459125 | 0.476416 | 0.329036 | 70.6492 | 10.6368 | 1.51888 | 134.531 | 0 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 2.13712 | 2.08985 |
| cpu_ms | 1.8756 | 1.46629 |
| minstructions | 1.88195 | 1.89888 |
| peak_rss_mib | 26.29 | 26.0121 |
| work_rss_mib | 12.5 | 0 |
