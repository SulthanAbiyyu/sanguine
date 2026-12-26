---
schema: sanguine-bench/v1
case: d2_log_loss_score
module: metrics
features: metrics.d2_log_loss_score
workload: 20000 samples, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 1.14e-14
max_rel_error: 1.14e-14
heap_allocs_per_run: 36
heap_bytes_per_run: 1133196
---

# d2_log_loss_score

20000 samples, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1197 | 0.251208 | 0.241458 | 0.258125 | 0.248383 | 99.0716 | 4.5907 | 1.01159 | 3.4375 | 0.625 |
| sklearn | 158 | 1.89027 | 1.85379 | 1.984 | 1.47629 | 77.7377 | 44.0041 | 6.61531 | 135.453 | 0.296875 |
| sklearn_1t | 148 | 1.94427 | 1.86129 | 2.44075 | 1.64473 | 80.707 | 44.2033 | 7.15536 | 137.797 | 2.6875 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.52472 | 7.73969 |
| cpu_ms | 5.9436 | 6.62175 |
| minstructions | 9.58549 | 9.62887 |
| peak_rss_mib | 39.4045 | 40.0864 |
| work_rss_mib | 0.475 | 4.3 |
