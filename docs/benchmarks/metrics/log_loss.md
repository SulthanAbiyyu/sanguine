---
schema: sanguine-bench/v1
case: log_loss
module: metrics
features: metrics.log_loss
workload: 20000 samples, 5 classes
date: 2026-12-26
machine: Apple M4, 10 cores, Darwin 25.6.0
blood: 0.0.23
scikit_learn: 1.10.0
numpy: 2.5.5
tolerance: 1e-12
max_abs_error: 2.22e-16
max_rel_error: 2.22e-16
heap_allocs_per_run: 20
heap_bytes_per_run: 608692
---

# log_loss

20000 samples, 5 classes

## Results

| impl | runs | wall_ms_median | wall_ms_min | wall_ms_p95 | cpu_ms | cpu_util_pct | minstructions | mcycles | peak_rss_mib | work_rss_mib |
|---|---|---|---|---|---|---|---|---|---|---|
| sanguine | 1714 | 0.175416 | 0.165583 | 0.181334 | 0.174742 | 99.8449 | 3.10078 | 0.70476 | 3.32812 | 0.53125 |
| sklearn | 228 | 1.3069 | 1.28433 | 1.34271 | 1.01341 | 76.9952 | 29.1463 | 4.48122 | 135.625 | 0.40625 |
| sklearn_1t | 230 | 1.30256 | 1.293 | 1.32492 | 0.933775 | 71.4459 | 29.1853 | 4.20707 | 135.516 | 0.28125 |

## Ratios

Above 1 means sanguine used less.

| metric | sklearn_over_sanguine | sklearn_1t_over_sanguine |
|---|---|---|
| wall_ms_median | 7.45027 | 7.42556 |
| cpu_ms | 5.79943 | 5.34373 |
| minstructions | 9.39969 | 9.41226 |
| peak_rss_mib | 40.7512 | 40.7183 |
| work_rss_mib | 0.764706 | 0.529412 |
