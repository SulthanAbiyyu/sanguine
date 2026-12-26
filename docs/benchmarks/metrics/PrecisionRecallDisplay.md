---
schema: sanguine-bench/v1
case: PrecisionRecallDisplay
module: metrics
features: metrics.PrecisionRecallDisplay
workload: 50000 binary labels and distinct scores; no drawing on either side
date: 2026-12-27
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 3.66e-15
max_rel_error: 3.66e-15
heap_allocs_per_run: 72
heap_bytes_per_run: 6595496
---

# PrecisionRecallDisplay

50000 binary labels and distinct scores; no drawing on either side

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 356 | 0.835708 | 0.800458 | 0.90175 | 0.841031 | 99.7737 | 17.4088 | 3.39767 | 11.0469 | 3.26562 |
| sklearn | 33 | 9.16517 | 9.06358 | 9.52662 | 7.08138 | 76.819 | 84.6673 | 31.1651 | 157.859 | 3.15625 |
| sklearn_1t | 33 | 9.20029 | 9.04375 | 9.51821 | 7.35759 | 79.7602 | 90.0544 | 32.1066 | 158.109 | 3.3125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 10.9669 | 11.009 |
| cpu_ms | 8.41988 | 8.7483 |
| minstructions | 4.86348 | 5.17292 |
| peak_rss_mib | 14.29 | 14.3126 |
| work_rss_mib | 0.966507 | 1.01435 |
